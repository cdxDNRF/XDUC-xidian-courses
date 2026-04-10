-- 插入示例赛题数据
INSERT INTO PROBLEMS VALUES ('[A01]', '外贸企业碳管理SAAS系统开发', '某企业', 'A');
INSERT INTO PROBLEMS VALUES ('[A02]', '基于百度飞桨的3D医疗数据智能解析平台', '百度', 'A');
INSERT INTO PROBLEMS VALUES ('[B01]', '自命题项目一', '[非企业类命题]', 'B');

-- 插入示例团队数据
INSERT INTO TEAMS VALUES ('2200007', 'Laplace变换队', '西南交通大学', '[A01]');
INSERT INTO TEAMS VALUES ('2200013', '云顶之上', '西南石油大学', '[A02]');

-- 插入示例成员数据
INSERT INTO MEMBERS VALUES ('郭宏宇', '男', '13547319570', '西南交通大学', '队员', '1', '2200007', '本科');
INSERT INTO MEMBERS VALUES ('张琴', '女', '13800138000', '西南交通大学', '队长', '2', '2200007', '本科');

-- 继续插入其他表的数据...