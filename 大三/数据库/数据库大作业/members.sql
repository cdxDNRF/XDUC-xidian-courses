-- 在CDX模式下创建Members表
CREATE TABLE CDX.Members (
    编号 VARCHAR(255) ,           -- 可能是团队编号或成员编号
    团队名称 VARCHAR(255) ,      -- 团队名称
    姓名 VARCHAR(255) ,           -- 成员姓名
    就读大学 VARCHAR(255) ,      -- 就读大学
    角色 VARCHAR(255) ,           -- 成员角色（如队长、队员等）
    PRIMARY KEY (编号, 姓名)              -- 联合主键，确保同团队内成员不重名
);

