-- 检查表结构
SELECT TABLE_NAME FROM USER_TABLES;

-- 测试触发器
INSERT INTO MEMBERS VALUES ('测试', '男', '123', '测试大学', '无效角色', '1', '2200007', '本科');
-- 应该报错：角色值必须为'队长'、'副队长'或'队员'