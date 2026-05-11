package com.meeting.rpc.server;

import com.meeting.rpc.api.MeetingService;
import org.apache.dubbo.config.ApplicationConfig;
import org.apache.dubbo.config.ProtocolConfig;
import org.apache.dubbo.config.RegistryConfig;
import org.apache.dubbo.config.ServiceConfig;
import org.apache.dubbo.config.bootstrap.DubboBootstrap;

/**
 * 服务端启动类
 * 启动Dubbo服务，暴露会议室预约服务接口
 * 使用直连模式，不依赖注册中心，方便本地运行
 */
public class ServerMain {

    /**
     * Dubbo服务端口
     */
    private static final int SERVICE_PORT = 20880;

    public static void main(String[] args) {
        System.out.println("=== 会议室预约系统服务端启动 ===");
        System.out.println("服务端口: " + SERVICE_PORT);
        System.out.println("服务接口: " + MeetingService.class.getName());
        System.out.println("启动时间: " + java.time.LocalDateTime.now());

        try {
            // 1. 创建应用配置
            ApplicationConfig applicationConfig = new ApplicationConfig("meeting-reservation-server");

            // 2. 创建协议配置（使用dubbo协议）
            ProtocolConfig protocolConfig = new ProtocolConfig();
            protocolConfig.setName("dubbo");
            protocolConfig.setPort(SERVICE_PORT);
            protocolConfig.setSerialization("hessian2");

            // 3. 创建服务配置
            ServiceConfig<MeetingService> serviceConfig = new ServiceConfig<>();
            serviceConfig.setInterface(MeetingService.class);
            serviceConfig.setRef(new MeetingServiceImpl());
            serviceConfig.setVersion("1.0.0");

            // 4. 使用直连模式，不注册到注册中心
            // 创建RegistryConfig，设置address="N/A"，关闭检查
            RegistryConfig registryConfig = new RegistryConfig();
            registryConfig.setAddress("N/A");
            registryConfig.setCheck(false);  // 关闭注册中心检查
            serviceConfig.setRegistry(registryConfig);

            // 5. 使用DubboBootstrap启动服务（避免使用过时的setApplication等方法）
            DubboBootstrap bootstrap = DubboBootstrap.getInstance();
            bootstrap.application(applicationConfig)
                    .protocol(protocolConfig)
                    .service(serviceConfig)
                    .start();

            System.out.println("=== 服务端启动成功 ===");
            System.out.println("服务已暴露，等待客户端连接...");
            System.out.println("按 Ctrl+C 停止服务");

            // 6. 阻塞主线程，保持服务运行
            Thread.currentThread().join();

        } catch (InterruptedException e) {
            System.out.println("服务端被中断，正在关闭...");
            Thread.currentThread().interrupt();
        } catch (Exception e) {
            System.err.println("服务端启动失败: " + e.getMessage());
            e.printStackTrace();
            System.exit(1);
        }
    }
}