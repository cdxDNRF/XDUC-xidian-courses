# ============================================================
# 全局配置 — 分布式日志采集分析和异常检测系统
# ============================================================

# --- 模拟设备列表 ---
DEVICE_IDS = ["device_1", "device_2", "device_3"]

# --- 日志采集参数 ---
LOG_INTERVAL_MS = 100           # 日志生成间隔（毫秒）
LOG_LEVELS = ["INFO", "WARN", "ERROR"]
LOG_LEVEL_WEIGHTS = [0.7, 0.2, 0.1]  # INFO/WARN/ERROR 概率分布

# 每种日志级别对应的消息模板
LOG_MESSAGES = {
    "INFO": [
        "系统运行正常",
        "CPU 使用率 35%",
        "内存使用率 42%",
        "磁盘空间充足",
        "网络连接正常",
        "服务响应时间 12ms",
    ],
    "WARN": [
        "CPU 使用率超过 75%",
        "内存使用率接近阈值",
        "磁盘写入延迟升高",
        "网络请求重试次数增加",
        "数据库连接池接近上限",
    ],
    "ERROR": [
        "CPU 使用率超过 95%",
        "内存不足，即将 OOM",
        "磁盘写入失败",
        "网络连接超时",
        "数据库连接池耗尽",
        "服务无响应",
    ],
}

# --- RabbitMQ 连接参数 ---
RABBITMQ_HOST = "localhost"
RABBITMQ_PORT = 5672
RABBITMQ_USER = "guest"
RABBITMQ_PASS = "guest"
EXCHANGE_NAME = "logs_exchange"
EXCHANGE_TYPE = "topic"

# --- 异常检测参数 ---
WINDOW_SIZE_N = 20              # 最近 N 条日志记录
REPORT_INTERVAL_T = 5           # 每 T 秒发布一次分析结果
ALERT_WINDOW_S = 10             # S 秒内 ERROR 占比超过阈值即告警
ALERT_ERROR_THRESHOLD = 0.5     # ERROR 占比阈值 50%

# --- 可视化服务参数 ---
FLASK_HOST = "0.0.0.0"
FLASK_PORT = 5000
HISTORY_MAX_LEN = 60            # 折线图保留最近 60 个数据点
