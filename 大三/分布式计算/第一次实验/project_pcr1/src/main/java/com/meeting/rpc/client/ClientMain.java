package com.meeting.rpc.client;

/**
 * 客户端启动类
 * 启动客户端命令行交互界面
 */
public class ClientMain {

    public static void main(String[] args) {
        System.out.println("=== 会议室预约系统客户端启动 ===");
        System.out.println("启动时间: " + java.time.LocalDateTime.now());
        System.out.println("正在初始化...");

        try {
            // 创建客户端菜单并显示
            ClientMenu clientMenu = new ClientMenu();
            clientMenu.showMenu();
        } catch (Exception e) {
            System.err.println("客户端启动失败: " + e.getMessage());
            e.printStackTrace();
            System.exit(1);
        }
    }
}