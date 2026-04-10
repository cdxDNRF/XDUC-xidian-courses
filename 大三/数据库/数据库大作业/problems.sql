-- 在CDX模式下创建赛题表 Problems
CREATE TABLE CDX.Problems (
    赛题号 VARCHAR(20) ,     -- 赛题唯一编号，设为主键
    赛题名 VARCHAR(200) ,       -- 赛题名称/题目
    出题企业 VARCHAR(100)               -- 出题的企业名称
);

-- 为表添加注释
COMMENT ON TABLE CDX.Problems IS '竞赛赛题信息表（A类赛道）';
COMMENT ON COLUMN CDX.Problems.赛题号 IS '赛题唯一编号，如A01、B02等';
COMMENT ON COLUMN CDX.Problems.赛题名 IS '赛题的具体名称或描述';
COMMENT ON COLUMN CDX.Problems.出题企业 IS '出题的企业名称（A类赛道特有）';