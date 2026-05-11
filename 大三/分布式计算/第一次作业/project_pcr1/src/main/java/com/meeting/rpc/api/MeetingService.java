package com.meeting.rpc.api;

import com.meeting.rpc.common.Meeting;
import java.util.List;

/**
 * 会议室预约服务接口
 * 定义客户端可以调用的所有RPC方法
 * 服务端需要实现此接口，客户端通过Dubbo代理调用
 */
public interface MeetingService {

    /**
     * 预约会议室接口
     * 内置业务校验：
     * 1. 校验预约的开始时间必须早于结束时间，不合法则返回false
     * 2. 校验同一个会议室在预约的时间段内不能存在已生效的预约，存在时间冲突则返回false
     * 3. 校验通过后，自动生成唯一的预约ID，保存预约信息，返回true
     *
     * @param meeting 预约信息（id字段由服务端自动生成，客户端不需要设置）
     * @return 预约成功返回true，失败返回false
     */
    boolean bookMeeting(Meeting meeting);

    /**
     * 根据预约ID查询会议预约信息
     *
     * @param meetingID 预约ID
     * @return 对应的预约信息，如果不存在该预约则返回null
     */
    Meeting queryByID(int meetingID);

    /**
     * 根据组织者姓名查询该用户的所有会议预约
     * 支持精准匹配（后续可以扩展为模糊匹配）
     *
     * @param organizerName 组织者姓名
     * @return 该组织者的所有预约列表，如果没有预约则返回空列表
     */
    List<Meeting> queryByOrganizer(String organizerName);

    /**
     * 取消指定ID的会议预约
     *
     * @param meetingID 预约ID
     * @return 如果不存在该预约则返回false，成功移除预约后返回true
     */
    boolean cancelMeeting(int meetingID);
}