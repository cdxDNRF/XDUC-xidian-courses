# 分布式日志采集分析和异常检测系统

西安电子科技大学 计算机科学与技术学院 — 分布式计算第二次作业

## 系统架构

```
                     Topic Exchange: logs_exchange
                     ┌──────────────────────────────┐
  logger_node         │                              │
  (device_1) ────────▶  log.device_1                 │
  (device_2) ────────▶  log.device_2                 │
  (device_3) ────────▶  log.device_3                 │
                     │                              │
                     └───────┬──────────┬───────────┘
                             │          │
                binding: log.*    binding: result.# / alert.#
                             │          │
                     ┌───────▼──┐  ┌───▼───────────┐
                     │ anomaly  │  │   visualizer   │
                     │ detector │  │  (Flask + SSE) │
                     └────┬─────┘  └───▲────────────┘
                          │            │
                     publish to:    SSE push
                     result.{id}    to browser
                     alert.{id}
```

三个独立进程通过 RabbitMQ Topic Exchange 解耦通信：

| 模块 | 职责 |
|------|------|
| `logger_node.py` | 多进程模拟多台设备，每 100ms 生成 JSON 日志并发布到 `log.{device_id}` |
| `anomaly_detector.py` | 订阅所有日志，按设备维护滑动窗口，定时发布分析结果，触发严重告警 |
| `visualizer.py` | Flask Web 服务 + SSE 实时推送，浏览器仪表盘展示各设备状态和趋势图 |

## 环境准备

### 1. 安装 RabbitMQ

**Windows：**

1. 安装 Erlang OTP：从 <https://github.com/erlang/otp/releases> 下载 `otp_win64_27.x.exe`，默认安装
2. 安装 RabbitMQ：从 <https://github.com/rabbitmq/rabbitmq-server/releases> 下载 `rabbitmq-server-windows-4.x.x.exe`
   - 可自定义安装路径（如 `D:\RabbitMQ Server`）
3. 将 sbin 目录加入系统 PATH：

   ```
   D:\RabbitMQ Server\rabbitmq_server-4.3.0\sbin
   ```

   （版本号根据实际安装调整）
4. 解决 Erlang Cookie 不匹配（Windows 服务以 SYSTEM 运行，CLI 以当前用户运行）：

   ```cmd
   :: 以管理员身份运行 CMD
   copy C:\Windows\System32\config\systemprofile\.erlang.cookie %USERPROFILE%\.erlang.cookie /Y
   ```

5. 启动服务（管理员 CMD）：

   ```cmd
   rabbitmq-service.bat start
   ```

6. 启用管理插件：

   ```cmd
   rabbitmq-plugins enable rabbitmq_management
   ```

   Web 管理界面：`http://localhost:15672`（guest / guest）

### 2. 创建 Python 虚拟环境

```bash
cd 分布式计算作业第二次作业
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. 验证环境

```bash
rabbitmqctl status           # 确认 RabbitMQ 运行中
python -c "import pika; import flask; print('OK')"
```

## 运行系统

打开 **三个终端**，均需先激活虚拟环境：

```bash
# 终端 1 — 启动日志采集节点（3 个设备进程）
python logger_node.py

# 终端 2 — 启动异常检测服务（消费日志，发布结果和告警）
python anomaly_detector.py

# 终端 3 — 启动可视化仪表盘
python visualizer.py
```

浏览器访问 **<http://localhost:5000>** 查看实时监控仪表盘。

## 配置参数

所有可调参数集中在 `config.py`：

```python
# 设备
DEVICE_IDS = ["device_1", "device_2", "device_3"]

# 日志生成
LOG_INTERVAL_MS = 100            # 日志间隔（毫秒）
LOG_LEVEL_WEIGHTS = [0.7, 0.2, 0.1]  # INFO/WARN/ERROR 概率

# 异常检测
WINDOW_SIZE_N = 20               # 滑动窗口大小
REPORT_INTERVAL_T = 5            # 分析结果发布间隔（秒）
ALERT_WINDOW_S = 10              # 告警检测时间窗口（秒）
ALERT_ERROR_THRESHOLD = 0.5      # ERROR 占比告警阈值

# 可视化
FLASK_PORT = 5000
```

### 测试告警

修改 `config.py` 让 ERROR 更容易触发：

```python
LOG_LEVEL_WEIGHTS = [0.3, 0.2, 0.5]   # 50% ERROR 概率
ALERT_ERROR_THRESHOLD = 0.3            # 降低告警阈值
```

重启所有服务后即可在仪表盘看到红色告警指示灯。

## 文件结构

```
├── config.py              # 全局可配置参数
├── requirements.txt       # Python 依赖
├── logger_node.py         # 日志采集节点
├── anomaly_detector.py    # 异常检测与统计分析微服务
├── visualizer.py          # 实时可视化 Web 服务
├── templates/
│   └── dashboard.html     # 前端仪表盘页面
└── README.md
```

## 技术栈

- **消息队列**：RabbitMQ (Topic Exchange)
- **后端**：Python 3.8+, pika, Flask, SSE
- **前端**：Chart.js (CDN), EventSource API
- **进程管理**：multiprocessing, threading
