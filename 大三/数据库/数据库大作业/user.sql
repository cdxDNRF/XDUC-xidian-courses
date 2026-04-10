-- 1. 创建高级管理员用户 (high_admin)
CREATE USER high_admin IDENTIFIED BY "Cdx13873485203";

-- 2. 创建普通管理员用户 (normal_admin)  
CREATE USER normal_admin IDENTIFIED BY "Cdx13873485203";

-- 3. 创建普通用户 (general_user)
CREATE USER general_user IDENTIFIED BY "Cdx13873485203";
-- 授予高级管理员DBA角色（达梦数据库最高权限）
GRANT DBA TO high_admin;
-- 1. 首先授予基本的CONNECT和RESOURCE权限
GRANT "PUBLIC", "RESOURCE" TO normal_admin;

-- 2. 授予对CDX模式下所有表的完整权限
GRANT SELECT, INSERT, UPDATE, DELETE ON CDX.Teams TO normal_admin;
GRANT SELECT, INSERT, UPDATE, DELETE ON CDX.Members TO normal_admin;
GRANT SELECT, INSERT, UPDATE, DELETE ON CDX.Tutors TO normal_admin;
GRANT SELECT, INSERT, UPDATE, DELETE ON CDX.Problems TO normal_admin;
GRANT SELECT, INSERT, UPDATE, DELETE ON CDX.teamproblems TO normal_admin;

-- 3. 授予数据导入权限
GRANT CREATE TABLE, DROP TABLE TO normal_admin;
GRANT INSERT ANY TABLE TO normal_admin;
GRANT SELECT ANY TABLE TO normal_admin;

-- 4. 授予其他可能需要的数据管理权限
GRANT CREATE VIEW TO normal_admin;           -- 允许创建视图
GRANT CREATE PROCEDURE TO normal_admin;      -- 允许创建存储过程
-- 1. 授予连接权限
GRANT "PUBLIC" TO general_user;

-- 2. 授予对所有表的查询权限
GRANT SELECT ON CDX.Teams TO general_user;
GRANT SELECT ON CDX.Members TO general_user;
GRANT SELECT ON CDX.Tutors TO general_user;
GRANT SELECT ON CDX.Problems TO general_user;
GRANT SELECT ON CDX.teamproblems TO general_user;

-- 3. 授予对获奖表的增删改查权限（假设有award_teams表）
-- 创建获奖表（如果不存在）
-- 3. 创建获奖表（修正后的正确语法）
CREATE TABLE CDX.award_teams (
    团队编号 VARCHAR(255) ,
    团队名称 VARCHAR(255) ,
    获奖等级 INT CHECK (获奖等级 IN (1, 2, 3)),  -- 1:一等奖, 2:二等奖, 3:三等奖
	证书编号 VARCHAR(255) ,
    FOREIGN KEY (团队编号) REFERENCES CDX.Teams(编号) ON DELETE CASCADE
);

-- 授予对获奖表的完整权限
GRANT SELECT, INSERT, UPDATE, DELETE ON CDX.award_teams TO general_user;