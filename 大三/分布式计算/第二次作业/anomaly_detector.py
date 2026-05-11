"""异常检测与统计分析微服务 — 订阅日志，按设备分析，定期发布结果和告警。"""
import json
import threading
import time
from collections import deque
from datetime import datetime

import pika

import config


class AnomalyDetector:
    def __init__(self):
        self.lock = threading.Lock()
        self.device_data = {}  # device_id → {records, error_count, warn_count, ...}
        for did in config.DEVICE_IDS:
            self.device_data[did] = {
                "records": deque(maxlen=config.WINDOW_SIZE_N),
                "last_error_time": None,
                "alert_active": False,
                "alert_count": 0,
            }

    def process_log(self, body):
        """处理一条日志，更新对应设备的滑动窗口和统计信息。"""
        log = json.loads(body.decode("utf-8"))
        device_id = log["device_id"]
        if device_id not in self.device_data:
            return

        with self.lock:
            entry = self.device_data[device_id]
            entry["records"].append(log)
            if log["log_level"] == "ERROR":
                entry["last_error_time"] = log["timestamp"]

    def compute_stats(self, device_id):
        """计算指定设备的统计信息（调用方需持有锁）。"""
        entry = self.device_data[device_id]
        records = entry["records"]
        total = len(records)
        if total == 0:
            return 0.0, 0.0

        error_count = sum(1 for r in records if r["log_level"] == "ERROR")
        warn_count = sum(1 for r in records if r["log_level"] == "WARN")
        return error_count / total, warn_count / total

    def check_alert(self, device_id):
        """
        检查 S 秒内的 ERROR 占比是否超过阈值。
        遍历滑动窗口内带时间戳的记录，筛选出最近 S 秒的日志进行计算。
        返回 (is_alert, error_ratio_in_window)。
        """
        entry = self.device_data[device_id]
        records = entry["records"]
        if not records:
            return False, 0.0

        now = datetime.now()
        window_logs = []
        for r in records:
            try:
                t = datetime.strptime(r["timestamp"], "%Y-%m-%d %H:%M:%S.%f")
            except ValueError:
                t = datetime.strptime(r["timestamp"], "%Y-%m-%d %H:%M:%S")
            if (now - t).total_seconds() <= config.ALERT_WINDOW_S:
                window_logs.append(r)

        if not window_logs:
            return False, 0.0

        error_count = sum(1 for r in window_logs if r["log_level"] == "ERROR")
        ratio = error_count / len(window_logs)
        is_alert = ratio > config.ALERT_ERROR_THRESHOLD
        return is_alert, ratio

    def publish_report(self, channel):
        """定时发布每个设备的分析结果和告警。"""
        while True:
            time.sleep(config.REPORT_INTERVAL_T)
            for device_id in config.DEVICE_IDS:
                with self.lock:
                    error_ratio, warn_ratio = self.compute_stats(device_id)
                    entry = self.device_data[device_id]
                    last_error = entry["last_error_time"]

                    # 告警判断
                    is_alert, alert_ratio = self.check_alert(device_id)
                    if is_alert and not entry["alert_active"]:
                        entry["alert_active"] = True
                        entry["alert_count"] += 1
                        alert_msg = {
                            "type": "alert",
                            "device_id": device_id,
                            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "error_ratio": round(alert_ratio, 3),
                            "message": f"严重告警! {config.ALERT_WINDOW_S}秒内ERROR占比 {alert_ratio:.1%}，超过 {config.ALERT_ERROR_THRESHOLD:.0%} 阈值",
                            "alert_count": entry["alert_count"],
                        }
                        channel.basic_publish(
                            exchange=config.EXCHANGE_NAME,
                            routing_key=f"alert.{device_id}",
                            body=json.dumps(alert_msg, ensure_ascii=False).encode("utf-8"),
                        )
                        print(f"[告警] {alert_msg['message']}")
                    elif not is_alert:
                        entry["alert_active"] = False

                    # 发布统计结果
                    result_msg = {
                        "type": "result",
                        "device_id": device_id,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "error_ratio": round(error_ratio, 3),
                        "warn_ratio": round(warn_ratio, 3),
                        "last_error_time": last_error,
                        "alert_active": entry["alert_active"],
                        "alert_count": entry["alert_count"],
                    }
                    channel.basic_publish(
                        exchange=config.EXCHANGE_NAME,
                        routing_key=f"result.{device_id}",
                        body=json.dumps(result_msg, ensure_ascii=False).encode("utf-8"),
                    )
                print(f"[统计] {device_id}: ERROR={error_ratio:.1%} WARN={warn_ratio:.1%} "
                      f"告警={'是' if result_msg['alert_active'] else '否'} "
                      f"累计告警={result_msg['alert_count']}")

    def start(self):
        """启动异常检测服务：连接 RabbitMQ 并开始消费。"""
        credentials = pika.PlainCredentials(config.RABBITMQ_USER, config.RABBITMQ_PASS)
        params = pika.ConnectionParameters(
            host=config.RABBITMQ_HOST, port=config.RABBITMQ_PORT, credentials=credentials,
            heartbeat=0,
        )
        connection = pika.BlockingConnection(params)
        channel = connection.channel()
        channel.exchange_declare(
            exchange=config.EXCHANGE_NAME, exchange_type=config.EXCHANGE_TYPE, durable=True
        )
        result = channel.queue_declare(queue="", exclusive=True)
        queue_name = result.method.queue
        channel.queue_bind(
            exchange=config.EXCHANGE_NAME, queue=queue_name, routing_key="log.*"
        )

        # 启动定时发布线程（需要独立 channel，pika 非线程安全）
        pub_conn = pika.BlockingConnection(params)
        pub_channel = pub_conn.channel()
        pub_channel.exchange_declare(
            exchange=config.EXCHANGE_NAME, exchange_type=config.EXCHANGE_TYPE, durable=True
        )
        timer = threading.Thread(target=self.publish_report, args=(pub_channel,), daemon=True)
        timer.start()

        print("异常检测服务已启动，等待日志消息...")

        def callback(ch, method, properties, body):
            self.process_log(body)

        channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)

        try:
            channel.start_consuming()
        except KeyboardInterrupt:
            print("\n异常检测服务已停止。")


if __name__ == "__main__":
    detector = AnomalyDetector()
    detector.start()
