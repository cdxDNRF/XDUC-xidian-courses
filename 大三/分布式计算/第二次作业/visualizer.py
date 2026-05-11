"""实时日志可视化监控微服务 — Flask + SSE 推送 + 后台 RabbitMQ 消费者。"""
import json
import queue
import threading

import pika
from flask import Flask, Response, render_template

import config

app = Flask(__name__)
sse_queue = queue.Queue()  # 线程安全的消息队列，SSE 端点从这里取数据


def rabbitmq_consumer():
    """后台线程：从 RabbitMQ 消费分析结果和告警消息，放入 SSE 队列。"""
    while True:
        try:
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
                exchange=config.EXCHANGE_NAME, queue=queue_name, routing_key="result.#"
            )
            channel.queue_bind(
                exchange=config.EXCHANGE_NAME, queue=queue_name, routing_key="alert.#"
            )

            def callback(ch, method, properties, body):
                sse_queue.put(body.decode("utf-8"))

            channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)
            print("可视化服务已连接到 RabbitMQ，等待分析结果...")
            channel.start_consuming()
        except (pika.exceptions.AMQPConnectionError, pika.exceptions.ConnectionClosed,
                pika.exceptions.StreamLostError, ConnectionResetError, OSError):
            print("RabbitMQ 连接断开，5秒后重连...")
            import time
            time.sleep(5)


@app.route("/")
def index():
    return render_template("dashboard.html", device_ids=config.DEVICE_IDS)


@app.route("/stream")
def stream():
    """SSE 端点，持续推送分析结果和告警消息到前端。"""
    def event_stream():
        while True:
            try:
                msg = sse_queue.get(timeout=30)
                yield f"data: {msg}\n\n"
            except queue.Empty:
                yield ": keepalive\n\n"

    return Response(
        event_stream(),
        mimetype="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


if __name__ == "__main__":
    consumer_thread = threading.Thread(target=rabbitmq_consumer, daemon=True)
    consumer_thread.start()
    print(f"可视化仪表盘启动: http://localhost:{config.FLASK_PORT}")
    app.run(host=config.FLASK_HOST, port=config.FLASK_PORT, debug=False, threaded=True)
