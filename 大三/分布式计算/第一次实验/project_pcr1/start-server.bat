@echo off
echo ========================================
echo   会议室预约系统 - 服务端启动
echo ========================================
echo 正在启动服务端...

REM 检查是否安装了Maven
where mvn >nul 2>nul
if %errorlevel% neq 0 (
    echo 错误: 未找到Maven命令
    echo 请确保已安装Maven并配置了环境变量
    pause
    exit /b 1
)

REM 使用exec插件启动服务端
mvn exec:java@server

if %errorlevel% neq 0 (
    echo 服务端启动失败
    pause
)