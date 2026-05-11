package com.meeting.rpc.server;

import com.meeting.rpc.api.MeetingService;
import com.meeting.rpc.common.Meeting;
import org.apache.dubbo.config.annotation.DubboService;

import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicInteger;

/**
 * 会议室预约服务实现类
 * 使用内存存储预约数据，通过ConcurrentHashMap保证线程安全
 * 使用AtomicInteger生成唯一ID
 * 通过@DubboService注解暴露为Dubbo服务
 */
@DubboService
public class MeetingServiceImpl implements MeetingService {

    /**
     * 使用ConcurrentHashMap存储预约数据，key为预约ID，value为预约对象
     */
    private final Map<Integer, Meeting> meetingMap = new ConcurrentHashMap<>();

    /**
     * 使用AtomicInteger生成唯一ID，保证线程安全
     */
    private final AtomicInteger idGenerator = new AtomicInteger(1);

    /**
     * 预约会议室接口实现
     * 1. 校验开始时间必须早于结束时间
     * 2. 校验同一个会议室在预约时间段内不能存在已生效的预约
     * 3. 校验通过后，自动生成唯一ID，保存预约信息
     *
     * @param meeting 预约信息（id字段由服务端自动生成）
     * @return 预约成功返回true，失败返回false
     */
    @Override
    public boolean bookMeeting(Meeting meeting) {
        // 1. 参数基础校验
        if (meeting == null || meeting.getStartTime() == null || meeting.getEndTime() == null) {
            System.out.println("【服务端】预约信息不完整，预约失败");
            return false;
        }

        // 2. 校验开始时间必须早于结束时间
        if (!meeting.getStartTime().isBefore(meeting.getEndTime())) {
            System.out.println("【服务端】开始时间必须早于结束时间，预约失败");
            return false;
        }

        // 3. 校验同一个会议室在预约时间段内不能存在已生效的预约
        String roomName = meeting.getRoomName();
        LocalDateTime newStart = meeting.getStartTime();
        LocalDateTime newEnd = meeting.getEndTime();

        for (Meeting existingMeeting : meetingMap.values()) {
            if (existingMeeting.getRoomName().equals(roomName)) {
                LocalDateTime existingStart = existingMeeting.getStartTime();
                LocalDateTime existingEnd = existingMeeting.getEndTime();

                // 检查时间是否重叠：新预约开始时间 < 现有预约结束时间 且 新预约结束时间 > 现有预约开始时间
                if (newStart.isBefore(existingEnd) && newEnd.isAfter(existingStart)) {
                    System.out.println("【服务端】会议室 " + roomName + " 在指定时间段内已被预约，预约失败");
                    return false;
                }
            }
        }

        // 4. 所有校验通过，生成唯一ID并保存预约
        int newId = idGenerator.getAndIncrement();
        meeting.setId(newId);
        meetingMap.put(newId, meeting);

        System.out.println("【服务端】预约成功，生成预约ID: " + newId);
        return true;
    }

    /**
     * 根据预约ID查询会议预约信息
     *
     * @param meetingID 预约ID
     * @return 对应的预约信息，如果不存在则返回null
     */
    @Override
    public Meeting queryByID(int meetingID) {
        Meeting meeting = meetingMap.get(meetingID);
        if (meeting == null) {
            System.out.println("【服务端】未找到ID为 " + meetingID + " 的预约");
        } else {
            System.out.println("【服务端】成功查询到ID为 " + meetingID + " 的预约");
        }
        return meeting;
    }

    /**
     * 根据组织者姓名查询该用户的所有会议预约
     * 当前实现为精准匹配，可扩展为模糊匹配
     *
     * @param organizerName 组织者姓名
     * @return 该组织者的所有预约列表
     */
    @Override
    public List<Meeting> queryByOrganizer(String organizerName) {
        List<Meeting> result = new ArrayList<>();

        if (organizerName == null || organizerName.trim().isEmpty()) {
            System.out.println("【服务端】组织者姓名为空，返回空列表");
            return result;
        }

        // 遍历所有预约，筛选出指定组织者的预约
        for (Meeting meeting : meetingMap.values()) {
            if (organizerName.equals(meeting.getOrganizerName())) {
                result.add(meeting);
            }
        }

        System.out.println("【服务端】查询到组织者 '" + organizerName + "' 的预约数量: " + result.size());
        return result;
    }

    /**
     * 取消指定ID的会议预约
     *
     * @param meetingID 预约ID
     * @return 如果不存在该预约则返回false，成功移除预约后返回true
     */
    @Override
    public boolean cancelMeeting(int meetingID) {
        Meeting removedMeeting = meetingMap.remove(meetingID);
        if (removedMeeting == null) {
            System.out.println("【服务端】取消预约失败，未找到ID为 " + meetingID + " 的预约");
            return false;
        }

        System.out.println("【服务端】成功取消ID为 " + meetingID + " 的预约");
        return true;
    }

    /**
     * 获取当前所有预约数量（用于测试和监控）
     *
     * @return 预约总数
     */
    public int getMeetingCount() {
        return meetingMap.size();
    }
}