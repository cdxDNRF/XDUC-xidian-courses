@echo off
echo ========================================
echo   会议室预约系统 - 客户端启动
echo ========================================
echo 正在启动客户端...
echo 注意：请确保服务端已启动（端口20880）
echo.

REM 检查是否安装了Maven
where mvn >nul 2>nul
if %errorlevel% neq 0 (
    echo 错误: 未找到Maven命令
    echo 请确保已安装Maven并配置了环境变量
    pause
    exit /b 1
)

REM 使用exec插件启动客户端
mvn exec:java@client

if %errorlevel% neq 0 (
    echo 客户端启动失败
    pause
)