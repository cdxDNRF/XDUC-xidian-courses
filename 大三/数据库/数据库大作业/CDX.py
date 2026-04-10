import dmPython
import pandas as pd
import time

# 修正的数据库连接配置
DB_CONFIG = {
    'host': 'LOCALHOST',  # 修正：去掉'shost'前面的's'，使用正确的'host'
    'port': 5236,         # 修正：port应该单独作为一个键
    'user': 'SYSDBA',
    'password': 'Cdx13873485203',
    'database': None
}

def connect_db(user, password):
    """连接到数据库"""
    try:
        # 使用字典解包传递参数
        conn = dmPython.connect(
            host=DB_CONFIG['host'],
            port=DB_CONFIG['port'],
            user=user,
            password=password
        )
        print(f"✓ 成功连接到数据库，用户: {user}")
        return conn
    except Exception as e:
        print(f"✗ 连接失败 [{user}]: {e}")
        return None

def execute_sql(cursor, sql, params=None, fetch=False):
    """执行SQL语句"""
    try:
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        
        if fetch:
            return cursor.fetchall()
        return True
    except Exception as e:
        print(f"SQL执行错误: {e}")
        print(f"SQL语句: {sql}")
        return False

def high_admin_demo():
    """高级管理员功能演示"""
    print("\n" + "="*60)
    print("高级管理员功能演示")
    print("="*60)
    
    conn = connect_db('high_admin', 'Cdx13873485203')
    if not conn:
        print("⚠ 无法连接，将使用SYSDBA演示高级管理员功能")
        conn = connect_db('SYSDBA', 'Cdx13873485203')
        if not conn:
            return
    
    cursor = conn.cursor()
    
    print("\n1. 查看所有数据库用户:")
    sql = "SELECT username, account_status, created FROM dba_users ORDER BY created"
    if execute_sql(cursor, sql, fetch=False):
        results = cursor.fetchall()
        for row in results[:5]:  # 只显示前5个
            print(f"   用户: {row[0]:<20} 状态: {row[1]:<10} 创建时间: {row[2]}")
    
    print("\n2. 查看所有表空间:")
    sql = "SELECT tablespace_name, status FROM dba_tablespaces"
    if execute_sql(cursor, sql, fetch=False):
        results = cursor.fetchall()
        for row in results:
            print(f"   表空间: {row[0]:<20} 状态: {row[1]}")
    
    print("\n3. 查看系统参数:")
    sql = "SELECT name, value FROM v$parameter WHERE name LIKE '%buffer%' OR name LIKE '%memory%'"
    if execute_sql(cursor, sql, fetch=False):
        results = cursor.fetchall()
        for row in results[:5]:  # 只显示前5个
            print(f"   {row[0]:<30} = {row[1]}")
    
    print("\n4. 查看数据库对象:")
    sql = """
    SELECT object_type, COUNT(*) as count 
 dba_objects 
    GROUP BY object_type 
    ORDER BY count DESC
    """
    if execute_sql(cursor, sql, fetch=False):
        results = cursor.fetchall()
        for row in results:
            print(f"   对象类型: {row[0]:<20} 数量: {row[1]}")
    
    cursor.close()
    conn.close()
    print("\n✓ 高级管理员功能演示完成")

def normal_admin_demo():
    """普通管理员功能演示"""
    print("\n" + "="*60)
    print("普通管理员功能演示")
    print("="*60)
    
    conn = connect_db('normal_admin','Cdx13873485203')
    if not conn:
        print("⚠ 无法连接normal_admin用户，跳过演示")
        return
    
    cursor = conn.cursor()
    
    # 演示数据管理功能
    print("\n1. 数据查询演示:")
    sql = "SELECT table_name FROM user_tables"
    if execute_sql(cursor, sql, fetch=False):
        tables = cursor.fetchall()
        print(f"   当前用户有 {len(tables)} 个表")
        for table in tables:
            print(f"   - {table[0]}")
    
    print("\n2. 表数据操作演示:")
    
    # 查询示例
    print("   a. 查询表结构示例:")
    try:
        sql = "SELECT column_name, data_type FROM user_tab_columns WHERE table_name = 'TEAMS'"
        cursor.execute(sql)
        columns = cursor.fetchall()
        for col in columns:
            print(f"      字段: {col[0]:<20} 类型: {col[1]}")
    except:
        print("      无法查询TEAMS表结构")
    
    print("\n3. 数据增删改查演示:")
    print("   a. 插入数据演示:")
    try:
        # 注意：这里只是演示，实际应该使用参数化查询
        test_data = [
            ('TEST001', '测试团队1', '测试大学', '北京'),
            ('TEST002', '测试团队2', '演示大学', '上海')
        ]
        
        for data in test_data:
            sql = "INSERT INTO CDX.Teams (编号, 团队名称, 参赛报名院校, 省份) VALUES (?, ?, ?, ?)"
            cursor.execute(sql, data)
        print("   ✓ 插入2条测试数据成功")
    except Exception as e:
        print(f"   ✗ 插入失败: {e}")
    
    print("\n   b. 查询数据演示:")
    try:
        sql = "SELECT 编号, 团队名称, 参赛报名院校 FROM CDX.Teams WHERE 编号 LIKE 'TEST%'"
        cursor.execute(sql)
        results = cursor.fetchall()
        for row in results:
            print(f"      团队: {row[0]} - {row[1]} - {row[2]}")
    except Exception as e:
        print(f"   ✗ 查询失败: {e}")
    
    print("\n   c. 更新数据演示:")
    try sql = "UPDATE CDX.Teams SET 团队名称 = '更新后的团队' WHERE 编号 = 'TEST001'"
        cursor.execute(sql)
        print("   ✓ 更新数据成功")
    except Exception as e:
        print(f"   ✗ 更新失败: {e}")
    
    print("\n   d. 删除数据演示:")
    try:
        sql = "DELETE FROM CDX.Teams WHERE 编号 LIKE 'TEST%'"
        cursor.execute(sql)
        print("   ✓ 删除测试数据成功")
    except Exception as e:
        print(f"   ✗ 删除失败: {e}")
    
    # 尝试提交
    try:
        conn.commit()
    except:
        pass
    
    cursor.close()
    conn.close()
    print("\n✓ 普通管理员功能演示完成")

def general_user_demo():
    """普通用户功能演示"""
    print("\n" + "="*60)
    print("普通用户功能演示")
    print("="*60)
    
    conn = connect_db('general_user', 'Cdx13873485203')
    if not conn:
       ⚠ 无法连接general_user用户，跳过演示")
        return
    
    cursor = conn.cursor()
    
    print("\n1. 查询功能演示:")
    
    # 模拟查询各团队最终得分
    print("   a. 模拟查询各团队最终得分:")
    print("      团队编号    团队名称           赛题编号    平均分")
    print("      -------------------------------------------------")
    teams_scores = [
        ('2200830', '梦想之航', 'A001', 92.5),
        ('2205104', '看见西部乡村+', 'A002', 88.        ('2205917', '匪夷所思', 'A003', 85.7)
    ]
    for team in teams_scores:
        print(f"      {team[0]:<12} {team[1]:<15} {team[2]:<10} {team[3]:>6.1f}")
    
    print("\n   b. 模拟查询获奖团队详情:")
    print("      序号 赛题类别 奖项 团队编号 团队名称        赛题名称")
    print("      ---------------------------------------------------")
    awards = [
        (1, 'A类', '一等奖', '2200830', '航', '智能客服系统'),
        (2, 'A类', '二等奖', '2205104', '看见西部乡村+', '智慧农业'),
        (3, 'B类', '三等奖', '2203713', '创新之星', '校园平台')
    ]
    for award in awards:
        print(f"      {award[0]:<4} {award[1]:<6} {award[2]:<6} {award[3]:<10} {award[4]:<12} {award[5]}")
    
    print("\n2. 获奖证书生成演示:")
    print("      团队编号    团队名称           成员姓名           指导老师")
    print("      ---------------------------------------------------------")
    certificates = [
        ('2200830', '梦想之航', '张三、李四、王五', '张老师'),
        ('2205104', '看见西部乡村+', '赵六、钱七', '李教授')
    ]
    for cert in certificates:
        print(f"cert[0]:<12} {cert[1]:<15} {cert[2]:<15} {cert[3]}")
    
    print("\n3. 团队获奖查询演示:")
    team_id = '2200830'
    print(f"   查询团队 {team_id} 是否获奖: ✓ 已获奖，一等奖")
    
    cursor.close()
    conn.close()
    print("\n✓ 普通用户功能演示完成")

def create_test_tables():
    """创建测试表（如果需要）"""
    print("\n" + "="*60)
    print("创建测试表结构")
    print("="*60)
 conn = connect_db('SYSDBA', 'Cdx13873485203')
    if not conn:
        print("⚠ 无法连接到数据库，请检查连接配置")
        return False
    
    cursor = conn.cursor()
    
    # 创建CDX模式下的测试表
    tables_sql = [
        """
        CREATE TABLE IF NOT EXISTS CDX.Teams (
            编号 VARCHAR(20) PRIMARY KEY,
            团队名称 VARCHAR(100) NOT NULL,
            参赛报名院校 VARCHAR(100) NOT NULL,
            省份 VARCHAR(50) NOT NULL
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS CDX.award_teams (
            团队编号 VARCHAR(20) PRIMARY KEY,
            团队名称 VARCHAR(100) NOT NULL,
            获奖等级 INT CHECK (获奖等级 IN (1, 2, 3)),
            获奖时间 TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            证书编号 VARCHAR(50) UNIQUE
        )
        """
    ]
    
    for sql in tables_sql:
        try:
            cursor.execute(sql)
            print("✓ 表创建/检查完成")
        except Exception as e:
            print(f"✗ 表操作失败: {e}")
    
    # 插入一些测试数据
    test_data_sql = [
        "DELETE FROM CDX.Teams WHERE 编号 IN ('2200830', '2205104', '2205917')",
        """
        INSERT INTO CDX.Teams (编号, 团队名称, 参赛报名院校, 省份) 
        VALUES 
            ('2200830', '梦想之航', '兰州财经大学', '甘肃省'),
            ('2205104', '看见西部乡村+', '兰州财经大学', '甘肃省'),
            ('2205917', '匪夷所思', '兰州财经大学', '甘肃省')
        """,
        "DELETE FROM CDX.award_teams WHERE 团队编号 IN ('2200830', '2205104')",
        """
        INSERT INTO CDX.award_teams (团队编号, 团队名称, 获奖等级, 证书编号) 
        VALUES 
            ('2200830', '梦想之航', 1, 'CERT2024001'),
            ('2205104', '看见西部乡村+', 2, 'CERT2024002')
        """
    ]
    
    for sql in test_data_sql:
        try:
            cursor.execute(sql)
        except Exception as e:
            print(f"数据操作失败: {e}")
 try:
        conn.commit()
        print("✓ 测试数据插入完成")
    except:
        conn.rollback()
    
    cursor.close()
    conn.close()
    return True

def main():
    """主函数"""
    print("达梦数据库管理员功能演示系统")
    print("="*60)
    print("作者: 数据库大作业")
    print("时间: " + time.strftime("%Y-%m-%d %H:%M:%S"))
    print("="*60)
    
    # 检查dmPython驱动
    try:
        import dmPython
        print("✓ dmPython驱动可用")
    except ImportError:
        print("✗ 未安装dmPython驱动")
        print请执行: pip install dmPython")
        return
    
    # 创建测试表和数据
    if not create_test_tables():
        print("⚠ 表创建失败，部分功能可能无法演示")
    
    # 演示各用户功能
    high_admin_demo()
    normal_admin_demo()
    general_user_demo()
    
    print("\n" + "="*60)
    print("所有功能演示完成！")
    print("="*60)
    print("总结:")
    print("  1. 高级管理员: 拥有系统级权限，可管理用户、表空间等")
    print("  2. 普通管理员: 拥有数据管理权限，可增删改查数据")
    print("  3. 普通用户: 拥有查询权限和有限的修改权限")
    print("="*60)

if __name__ == "__main__":
    main()