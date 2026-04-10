package com.meeting.rpc.client;

import com.meeting.rpc.api.MeetingService;
import com.meeting.rpc.common.Meeting;
import org.apache.dubbo.config.ApplicationConfig;
import org.apache.dubbo.config.ReferenceConfig;
import org.apache.dubbo.config.RegistryConfig;
import org.apache.dubbo.config.bootstrap.DubboBootstrap;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.util.List;
import java.util.Scanner;

/**
 * 客户端命令行交互菜单
 * 提供友好的用户界面，通过RPC调用服务端接口
 */
public class ClientMenu {

    /**
     * 服务端地址（直连模式）
     */
    private static final String SERVER_ADDRESS = "127.0.0.1:20880";

    /**
     * Dubbo服务引用
     */
    private MeetingService meetingService;

    /**
     * 日期时间格式化器
     */
    private static final DateTimeFormatter DATE_TIME_FORMATTER =
            DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm");

    /**
     * 输入扫描器
     */
    private final Scanner scanner = new Scanner(System.in);

    /**
     * 构造函数，初始化Dubbo服务引用
     */
    public ClientMenu() {
        initService();
    }

    /**
     * 初始化Dubbo服务引用（直连模式）
     * 使用DubboBootstrap API（Dubbo 3.x推荐方式），避免过时API警告
     */
    private void initService() {
        try {
            System.out.println("正在连接服务端 " + SERVER_ADDRESS + " ...");

            // 1. 创建应用配置
            ApplicationConfig applicationConfig = new ApplicationConfig("meeting-reservation-client");

            // 2. 创建RegistryConfig用于直连模式
            RegistryConfig registryConfig = new RegistryConfig("N/A");
            registryConfig.setCheck(false);  // 关闭注册中心检查

            // 3. 使用DubboBootstrap构建器模式
            DubboBootstrap bootstrap = DubboBootstrap.getInstance();

            // 4. 配置引用（使用ReferenceConfig对象，然后通过DubboBootstrap启动）
            ReferenceConfig<MeetingService> referenceConfig = new ReferenceConfig<>();
            referenceConfig.setInterface(MeetingService.class);
            referenceConfig.setUrl("dubbo://" + SERVER_ADDRESS);
            referenceConfig.setVersion("1.0.0");
            referenceConfig.setTimeout(5000);
            referenceConfig.setRegistry(registryConfig);

            // 5. 使用DubboBootstrap启动（确保ApplicationConfig生效）
            bootstrap.application(applicationConfig)
                    .reference(referenceConfig)
                    .start();

            // 6. 获取服务引用
            meetingService = referenceConfig.get();

            if (meetingService != null) {
                System.out.println("服务连接成功！");
            } else {
                System.err.println("服务连接失败，请检查服务端是否启动");
                System.exit(1);
            }
        } catch (Exception e) {
            System.err.println("初始化服务失败: " + e.getMessage());
            System.err.println("请确保服务端已启动，地址: " + SERVER_ADDRESS);
            e.printStackTrace();  // 添加堆栈跟踪以帮助调试
            System.exit(1);
        }
    }

    /**
     * 显示主菜单并处理用户选择
     */
    public void showMenu() {
        boolean running = true;

        while (running) {
            System.out.println("\n========== 会议室预约系统 ==========");
            System.out.println("1. 预约会议室");
            System.out.println("2. 根据ID查询预约详情");
            System.out.println("3. 根据组织者姓名查询我的所有预约");
            System.out.println("4. 取消指定预约");
            System.out.println("5. 退出系统");
            System.out.print("请选择操作 (1-5): ");

            String choice = scanner.nextLine().trim();

            switch (choice) {
                case "1":
                    bookMeeting();
                    break;
                case "2":
                    queryByID();
                    break;
                case "3":
                    queryByOrganizer();
                    break;
                case "4":
                    cancelMeeting();
                    break;
                case "5":
                    System.out.println("感谢使用，再见！");
                    running = false;
                    break;
                default:
                    System.out.println("输入无效，请重新选择 1-5");
            }
        }

        scanner.close();
    }

    /**
     * 预约会议室功能
     */
    private void bookMeeting() {
        System.out.println("\n--- 预约会议室 ---");

        try {
            Meeting meeting = new Meeting();

            // 组织者姓名
            System.out.print("请输入组织者姓名: ");
            String organizer = scanner.nextLine().trim();
            if (organizer.isEmpty()) {
                System.out.println("组织者姓名不能为空");
                return;
            }
            meeting.setOrganizerName(organizer);

            // 会议室名称
            System.out.print("请输入会议室名称: ");
            String roomName = scanner.nextLine().trim();
            if (roomName.isEmpty()) {
                System.out.println("会议室名称不能为空");
                return;
            }
            meeting.setRoomName(roomName);

            // 会议主题
            System.out.print("请输入会议主题: ");
            String topic = scanner.nextLine().trim();
            if (topic.isEmpty()) {
                System.out.println("会议主题不能为空");
                return;
            }
            meeting.setTopic(topic);

            // 开始时间
            LocalDateTime startTime = inputDateTime("请输入预约开始时间 (格式: yyyy-MM-dd HH:mm): ");
            if (startTime == null) return;
            meeting.setStartTime(startTime);

            // 结束时间
            LocalDateTime endTime = inputDateTime("请输入预约结束时间 (格式: yyyy-MM-dd HH:mm): ");
            if (endTime == null) return;
            meeting.setEndTime(endTime);

            // 参与人数
            System.out.print("请输入参与人数: ");
            String participantsStr = scanner.nextLine().trim();
            int participants;
            try {
                participants = Integer.parseInt(participantsStr);
                if (participants <= 0) {
                    System.out.println("参与人数必须大于0");
                    return;
                }
            } catch (NumberFormatException e) {
                System.out.println("参与人数必须是整数");
                return;
            }
            meeting.setParticipants(participants);

            // 调用RPC服务
            System.out.println("正在提交预约...");
            boolean success = meetingService.bookMeeting(meeting);

            if (success) {
                System.out.println("✅ 预约成功！");
            } else {
                System.out.println("❌ 预约失败，请检查输入信息或时间冲突");
            }

        } catch (Exception e) {
            System.err.println("预约过程中发生错误: " + e.getMessage());
        }
    }

    /**
     * 根据ID查询预约详情
     */
    private void queryByID() {
        System.out.println("\n--- 根据ID查询预约详情 ---");

        System.out.print("请输入预约ID: ");
        String idStr = scanner.nextLine().trim();

        try {
            int meetingID = Integer.parseInt(idStr);
            System.out.println("正在查询预约ID: " + meetingID + " ...");

            Meeting meeting = meetingService.queryByID(meetingID);

            if (meeting != null) {
                System.out.println("✅ 查询成功！");
                System.out.println(meeting);
            } else {
                System.out.println("❌ 未找到ID为 " + meetingID + " 的预约");
            }
        } catch (NumberFormatException e) {
            System.out.println("预约ID必须是整数");
        } catch (Exception e) {
            System.err.println("查询过程中发生错误: " + e.getMessage());
        }
    }

    /**
     * 根据组织者姓名查询所有预约
     */
    private void queryByOrganizer() {
        System.out.println("\n--- 根据组织者姓名查询我的所有预约 ---");

        System.out.print("请输入组织者姓名: ");
        String organizerName = scanner.nextLine().trim();

        if (organizerName.isEmpty()) {
            System.out.println("组织者姓名不能为空");
            return;
        }

        System.out.println("正在查询组织者 '" + organizerName + "' 的所有预约...");

        try {
            List<Meeting> meetings = meetingService.queryByOrganizer(organizerName);

            if (meetings.isEmpty()) {
                System.out.println("组织者 '" + organizerName + "' 暂无预约记录");
            } else {
                System.out.println("✅ 查询成功，共找到 " + meetings.size() + " 条预约记录：");
                for (int i = 0; i < meetings.size(); i++) {
                    System.out.println("\n【记录 " + (i + 1) + "】");
                    System.out.println(meetings.get(i));
                }
            }
        } catch (Exception e) {
            System.err.println("查询过程中发生错误: " + e.getMessage());
        }
    }

    /**
     * 取消指定预约
     */
    private void cancelMeeting() {
        System.out.println("\n--- 取消指定预约 ---");

        System.out.print("请输入要取消的预约ID: ");
        String idStr = scanner.nextLine().trim();

        try {
            int meetingID = Integer.parseInt(idStr);
            System.out.println("正在取消预约ID: " + meetingID + " ...");

            boolean success = meetingService.cancelMeeting(meetingID);

            if (success) {
                System.out.println("✅ 预约取消成功！");
            } else {
                System.out.println("❌ 取消预约失败，未找到ID为 " + meetingID + " 的预约");
            }
        } catch (NumberFormatException e) {
            System.out.println("预约ID必须是整数");
        } catch (Exception e) {
            System.err.println("取消预约过程中发生错误: " + e.getMessage());
        }
    }

    /**
     * 输入日期时间
     *
     * @param prompt 提示信息
     * @return 解析后的LocalDateTime，如果输入无效则返回null
     */
    private LocalDateTime inputDateTime(String prompt) {
        while (true) {
            System.out.print(prompt);
            String input = scanner.nextLine().trim();

            if (input.isEmpty()) {
                System.out.println("时间不能为空");
                return null;
            }

            try {
                return LocalDateTime.parse(input, DATE_TIME_FORMATTER);
            } catch (DateTimeParseException e) {
                System.out.println("时间格式错误，请使用 yyyy-MM-dd HH:mm 格式，例如: 2023-10-01 14:30");
                System.out.print("是否重新输入? (y/n): ");
                String retry = scanner.nextLine().trim();
                if (!retry.equalsIgnoreCase("y")) {
                    return null;
                }
            }
        }
    }
}