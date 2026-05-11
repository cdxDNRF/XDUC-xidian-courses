"""日志采集节点 — 每个进程模拟一台设备，定时发布日志到 RabbitMQ。"""
import json
import random
import time
import multiprocessing
from datetime import datetime

import pika

import config


def generate_log(device_id):
    """生成一条随机日志记录。"""
    level = random.choices(config.LOG_LEVELS, weights=config.LOG_LEVEL_WEIGHTS, k=1)[0]
    message = random.choice(config.LOG_MESSAGES[level])
    return {
        "device_id": device_id,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3],
        "log_level": level,
        "message": message,
    }


def run_logger(device_id):
    """单个日志采集进程的主循环。"""
    connection = None
    channel = None

    def connect():
        nonlocal connection, channel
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

    connect()
    routing_key = f"log.{device_id}"
    print(f"[{device_id}] 日志采集节点已启动，routing_key={routing_key}")

    while True:
        try:
            log_entry = generate_log(device_id)
            body = json.dumps(log_entry, ensure_ascii=False)
            channel.basic_publish(
                exchange=config.EXCHANGE_NAME,
                routing_key=routing_key,
                body=body.encode("utf-8"),
                properties=pika.BasicProperties(delivery_mode=1),
            )
            print(f"[{device_id}] [{log_entry['log_level']:5s}] {log_entry['message']}")
            time.sleep(config.LOG_INTERVAL_MS / 1000.0)
        except (pika.exceptions.ConnectionClosed, pika.exceptions.AMQPConnectionError,
                pika.exceptions.StreamLostError, ConnectionResetError, OSError):
            print(f"[{device_id}] 连接断开，5秒后重连...")
            time.sleep(5)
            connect()


if __name__ == "__main__":
    processes = []
    for did in config.DEVICE_IDS:
        p = multiprocessing.Process(target=run_logger, args=(did,), daemon=True)
        p.start()
        processes.append(p)
        time.sleep(0.3)  # 错开启动，避免同时争抢连接

    print(f"已启动 {len(processes)} 个日志采集节点。按 Ctrl+C 停止。")
    try:
        for p in processes:
            p.join()
    except KeyboardInterrupt:
        print("\n正在停止所有采集节点...")
        for p in processes:
            p.terminate()
