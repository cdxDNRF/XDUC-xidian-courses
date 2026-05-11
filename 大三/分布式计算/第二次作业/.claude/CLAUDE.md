# CLAUDE.md — 分布式计算作业项目指令

## 项目概述

本项目是西安电子科技大学分布式计算课程的第二次作业：**分布式日志采集分析和异常检测系统**，基于 RabbitMQ 消息队列实现三个解耦的微服务组件。

## 技术栈

- **消息中间件**：RabbitMQ，Topic Exchange 模式
- **语言**：Python 3.8+
- **MQ 库**：pika（阻塞式连接，需注意线程安全——生产和消费必须使用独立连接）
- **Web 框架**：Flask + SSE（Server-Sent Events），非 WebSocket
- **前端**：Chart.js CDN + EventSource API，零构建工具
- **进程模型**：`multiprocessing.Process` 启动日志采集节点，`threading.Thread` 处理后台定时任务

## 文件结构与职责

| 文件 | 角色 | 输入 | 输出 |
|------|------|------|------|
| `config.py` | 唯一配置入口 | — | 被所有模块 import |
| `logger_node.py` | 日志生产者 | — | 向 `log.{device_id}` 发布 JSON 日志 |
| `anomaly_detector.py` | 消费者 + 生产者 | 订阅 `log.*` | 发布 `result.{device_id}` 和 `alert.{device_id}` |
| `visualizer.py` | 消费者 + Web 服务 | 订阅 `result.#` 和 `alert.#` | SSE 推送到浏览器 |
| `templates/dashboard.html` | 前端 | SSE 事件流 | Chart.js 实时折线图 + 状态卡片 |

## 消息格式

### 日志消息 (log.*)
```json
{
    "device_id": "device_1",
    "timestamp": "2025-03-31 12:00:00.123",
    "log_level": "INFO",
    "message": "系统运行正常"
}
```

### 分析结果 (result.*)
```json
{
    "type": "result",
    "device_id": "device_1",
    "timestamp": "...",
    "error_ratio": 0.15,
    "warn_ratio": 0.25,
    "last_error_time": "..." or null,
    "alert_active": false,
    "alert_count": 3
}
```

### 告警消息 (alert.*)
```json
{
    "type": "alert",
    "device_id": "device_1",
    "timestamp": "...",
    "error_ratio": 0.6,
    "message": "严重告警! 10秒内ERROR占比 60%，超过 50% 阈值",
    "alert_count": 4
}
```

## 关键设计决策

1. **Topic Exchange 而非 Direct**：支持按模式匹配订阅（`log.*`、`result.#`），方便扩展设备数量
2. **告警防抖**：`alert_active` 标志位确保同一轮告警条件只发一次告警消息，条件解除后才可再次触发
3. **报警窗口与滑动窗口分离**：`WINDOW_SIZE_N` 控制内存中保留的记录数（滑动窗口），`ALERT_WINDOW_S` 控制告警判定的时间范围
4. **pika 线程安全**：消费者线程和发布者线程各自持有独立的 `BlockingConnection` 和 `channel`
5. **SSE 而非轮询**：前端通过 EventSource 长连接接收推送，避免频繁 HTTP 轮询

## 常见操作

### 启动顺序

必须按顺序启动：先日志节点和异常检测服务（任意先后），最后可视化服务。RabbitMQ 需要提前运行。

### 测试告警

修改 `config.py`：
```python
LOG_LEVEL_WEIGHTS = [0.3, 0.2, 0.5]  # 提高 ERROR 概率
ALERT_ERROR_THRESHOLD = 0.3           # 降低告警阈值
```
重启动所有进程，仪表盘应出现红色闪烁的告警标签。

### 增加设备

在 `config.py` 的 `DEVICE_IDS` 列表中添加新的 `device_id`，重启所有服务即可。仪表盘会自动为新设备创建卡片。

### 调试

- RabbitMQ 管理界面：`http://localhost:15672`，可查看 exchange、queue 绑定和消息流量
- `rabbitmqctl list_queues`：查看队列消息堆积
- `rabbitmqctl list_exchanges`：查看 exchange 列表

## 注意事项

- 日志时间戳精确到毫秒（`.%f` 3位），异常检测的时间解析兼容有无毫秒两种情况
- `logger_node.py` 按 `daemon=True` 启动子进程，主进程退出时自动回收
- `visualizer.py` 的 Flask 以 `debug=False` 运行（避免 reloader 导致双重 RabbitMQ 连接）
- 所有中文日志消息和前端文本使用 UTF-8 编码（`ensure_ascii=False`）
