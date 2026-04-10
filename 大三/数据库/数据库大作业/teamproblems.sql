-- 在CDX模式下创建团队-赛题选择关系表
CREATE TABLE CDX.teamproblems (
    团队编号 VARCHAR(255) ,      -- 引用Teams表的编号
    赛题名称 VARCHAR(255) ,     -- 赛题名称
    分类 VARCHAR(255)           -- 赛道分类：A类或B类
);
