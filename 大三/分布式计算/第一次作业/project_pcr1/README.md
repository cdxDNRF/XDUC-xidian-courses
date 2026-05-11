# 基于RPC技术的会议室预约管理系统

## 项目简介
本项目是一个基于Apache Dubbo RPC框架的会议室预约管理系统，实现了服务端和客户端的分离架构。服务端负责预约数据的存储和管理，客户端提供命令行交互界面，两者通过RPC通信完成预约业务。

## 功能特性
- **预约会议室**：输入会议室信息、时间、参与人数等完成预约，服务端自动校验时间冲突
- **查询预约**：支持按预约ID查询详情，按组织者姓名查询所有预约
- **取消预约**：根据预约ID取消已预约的会议室
- **数据校验**：自动校验时间合法性、会议室时间冲突等业务规则
- **线程安全**：服务端使用ConcurrentHashMap存储数据，AtomicInteger生成ID，保证线程安全

## 技术栈
- **Java 8+**
- **Apache Dubbo 3.0.7**（RPC框架，直连模式，无需注册中心）
- **Maven 3.6+**（项目构建和依赖管理）
- **Hessian2**（序列化协议）
- **Netty**（网络通信）

## 环境要求
- JDK 1.8 或更高版本
- Maven 3.6 或更高版本
- 操作系统：Windows/Linux/macOS（支持命令行环境）

## 项目结构
```
src/main/java/com/meeting/rpc/
├── api/                    # RPC接口定义
│   └── MeetingService.java
├── client/                 # 客户端代码
│   ├── ClientMain.java     # 客户端启动类
│   └── ClientMenu.java     # 客户端交互菜单
├── common/                 # 公共类
│   └── Meeting.java        # 预约实体类
└── server/                 # 服务端代码
    ├── ServerMain.java     # 服务端启动类
    └── MeetingServiceImpl.java # 服务实现类
```

## 重要提示：命令行格式
如果您遇到类似 `Unknown lifecycle phase ".mainClass=..."` 的错误，请检查命令行格式：
1. **使用双引号**：`mvn exec:java -Dexec.mainClass="com.meeting.rpc.server.ServerMain"`
2. **简化命令**：使用配置好的exec插件命令 `mvn exec:java@server` 或 `mvn exec:java@client`
3. **注意空格**：确保命令中各个参数之间有空格
4. **使用启动脚本**：Windows用户可以直接双击 `start-server.bat` 和 `start-client.bat` 启动

## 快速开始

### 1. 编译项目
```bash
# 在项目根目录执行
mvn clean compile
```

### 2. 启动服务端
```bash
# 方法1：使用exec插件简化命令（推荐）
mvn exec:java@server

# 方法2：使用完整的exec命令
mvn exec:java -Dexec.mainClass="com.meeting.rpc.server.ServerMain"

# 方法3：直接运行class文件（需要先编译）
java -cp target/classes com.meeting.rpc.server.ServerMain
```
服务端启动后输出：
```
=== 会议室预约系统服务端启动 ===
服务端口: 20880
服务接口: com.meeting.rpc.api.MeetingService
启动时间: 2023-10-01T10:00:00
=== 服务端启动成功 ===
服务已暴露，等待客户端连接...
按 Ctrl+C 停止服务
```

### 3. 启动客户端
```bash
# 新开一个终端窗口，启动客户端

# 方法1：使用exec插件简化命令（推荐）
mvn exec:java@client

# 方法2：使用完整的exec命令
mvn exec:java -Dexec.mainClass="com.meeting.rpc.client.ClientMain"

# 方法3：直接运行class文件（需要先编译）
java -cp target/classes com.meeting.rpc.client.ClientMain
```
客户端启动后显示交互菜单。

### 4. 使用系统
客户端菜单提供以下功能：
1. **预约会议室**：输入组织者、会议室、时间等信息完成预约
2. **根据ID查询预约详情**：输入预约ID查看详细信息
3. **根据组织者姓名查询我的所有预约**：输入组织者姓名查看其所有预约
4. **取消指定预约**：输入预约ID取消预约
5. **退出系统**：退出客户端

## 运行示例
```
========== 会议室预约系统 ==========
1. 预约会议室
2. 根据ID查询预约详情
3. 根据组织者姓名查询我的所有预约
4. 取消指定预约
5. 退出系统
请选择操作 (1-5): 1

--- 预约会议室 ---
请输入组织者姓名: 张三
请输入会议室名称: 201会议室
请输入会议主题: 项目周会
请输入预约开始时间 (格式: yyyy-MM-dd HH:mm): 2023-10-01 14:30
请输入预约结束时间 (格式: yyyy-MM-dd HH:mm): 2023-10-01 16:00
请输入参与人数: 10
正在提交预约...
✅ 预约成功！
```

## 打包说明
项目使用Maven Assembly插件打包成可执行JAR：
```bash
# 打包项目（包含所有依赖）
mvn clean package
```
生成的JAR文件位于 `target/meeting-reservation-system-1.0-SNAPSHOT-jar-with-dependencies.jar`

可以直接运行：
```bash
# 启动服务端
java -jar target/meeting-reservation-system-1.0-SNAPSHOT-jar-with-dependencies.jar com.meeting.rpc.server.ServerMain

# 启动客户端
java -jar target/meeting-reservation-system-1.0-SNAPSHOT-jar-with-dependencies.jar com.meeting.rpc.client.ClientMain
```

## 注意事项
1. **运行顺序**：必须先启动服务端，再启动客户端
2. **端口占用**：如果20880端口被占用，可以修改ServerMain.java中的SERVICE_PORT常量
3. **时间格式**：输入时间时请严格使用 `yyyy-MM-dd HH:mm` 格式（24小时制）
4. **服务连接**：如果客户端连接失败，请检查服务端是否已启动，地址是否为127.0.0.1:20880

