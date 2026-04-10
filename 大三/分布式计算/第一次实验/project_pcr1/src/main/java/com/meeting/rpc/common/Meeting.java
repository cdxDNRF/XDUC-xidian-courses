package com.meeting.rpc.common;

import java.io.Serializable;
import java.time.LocalDateTime;
import java.util.Objects;

/**
 * 会议室预约实体类
 * 包含预约的所有基本信息，通过RPC在客户端和服务端之间传输
 * 实现Serializable接口以支持序列化
 */
public class Meeting implements Serializable {
    private static final long serialVersionUID = 1L;

    /**
     * 预约ID，唯一标识，由服务端自动生成
     */
    private int id;

    /**
     * 组织者姓名
     */
    private String organizerName;

    /**
     * 会议室名称
     */
    private String roomName;

    /**
     * 会议主题
     */
    private String topic;

    /**
     * 预约开始时间
     */
    private LocalDateTime startTime;

    /**
     * 预约结束时间
     */
    private LocalDateTime endTime;

    /**
     * 参与人数
     */
    private int participants;

    /**
     * 无参构造方法
     */
    public Meeting() {
    }

    /**
     * 全参构造方法
     * @param id 预约ID
     * @param organizerName 组织者姓名
     * @param roomName 会议室名称
     * @param topic 会议主题
     * @param startTime 开始时间
     * @param endTime 结束时间
     * @param participants 参与人数
     */
    public Meeting(int id, String organizerName, String roomName, String topic,
                   LocalDateTime startTime, LocalDateTime endTime, int participants) {
        this.id = id;
        this.organizerName = organizerName;
        this.roomName = roomName;
        this.topic = topic;
        this.startTime = startTime;
        this.endTime = endTime;
        this.participants = participants;
    }

    // Getter和Setter方法
    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getOrganizerName() {
        return organizerName;
    }

    public void setOrganizerName(String organizerName) {
        this.organizerName = organizerName;
    }

    public String getRoomName() {
        return roomName;
    }

    public void setRoomName(String roomName) {
        this.roomName = roomName;
    }

    public String getTopic() {
        return topic;
    }

    public void setTopic(String topic) {
        this.topic = topic;
    }

    public LocalDateTime getStartTime() {
        return startTime;
    }

    public void setStartTime(LocalDateTime startTime) {
        this.startTime = startTime;
    }

    public LocalDateTime getEndTime() {
        return endTime;
    }

    public void setEndTime(LocalDateTime endTime) {
        this.endTime = endTime;
    }

    public int getParticipants() {
        return participants;
    }

    public void setParticipants(int participants) {
        this.participants = participants;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Meeting meeting = (Meeting) o;
        return id == meeting.id;
    }

    @Override
    public int hashCode() {
        return Objects.hash(id);
    }

    @Override
    public String toString() {
        return "预约信息 {" +
                "预约ID=" + id +
                ", 组织者='" + organizerName + '\'' +
                ", 会议室='" + roomName + '\'' +
                ", 主题='" + topic + '\'' +
                ", 开始时间=" + startTime +
                ", 结束时间=" + endTime +
                ", 参与人数=" + participants +
                '}';
    }
}