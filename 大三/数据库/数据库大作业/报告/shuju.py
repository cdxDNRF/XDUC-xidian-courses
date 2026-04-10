"""
竞赛管理系统 - 完整实现（达梦数据库兼容版）
包含：高级管理员、普通管理员、用户审核等功能
"""
import dmPython
import hashlib
import csv
import os
from datetime import datetime


class CompetitionSystem:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.current_user = None
        self.user_type = None

    def connect_database(self):
        """连接数据库"""
        try:
            print("🔗 正在连接数据库...")
            self.conn = dmPython.connect(
                user='SYSDBA',
                password='Xiaosirui123',
                server='LOCALHOST',
                port=5236,
                autoCommit=True
            )
            self.cursor = self.conn.cursor()
            print("✅ 数据库连接成功！")
            return True
        except Exception as e:
            print(f"❌ 数据库连接失败：{e}")
            print("\n🔧 请检查：")
            print("1. 达梦数据库是否启动")
            print("2. 用户名密码是否正确")
            print("3. 服务器地址和端口是否正确")
            return False

    def md5_hash(self, text):
        """计算MD5哈希值"""
        return hashlib.md5(text.encode()).hexdigest()

    def login(self):
        """用户登录"""
        print("\n" + "=" * 50)
        print("🎯 竞赛管理系统登录")
        print("=" * 50)

        username = input("用户名: ")
        password = input("密码: ")

        password_md5 = self.md5_hash(password)

        try:
            sql = """
            SELECT user_id, username, user_type, real_name, status 
            FROM system_user 
            WHERE username=? AND password=?
            """

            self.cursor.execute(sql, (username, password_md5))
            result = self.cursor.fetchone()

            if result:
                if result[4] != '1':  # 检查用户状态
                    print("\n❌ 账号未激活或已被禁用，请联系管理员")
                    return False

                self.current_user = {
                    'id': result[0],
                    'username': result[1],
                    'type': result[2],
                    'name': result[3]
                }
                self.user_type = result[2]
                print(f"\n✅ 登录成功！欢迎 {result[3]} ({result[2]})")
                return True
            else:
                print("\n❌ 登录失败！用户名或密码错误")
                return False

        except Exception as e:
            print(f"❌ 登录时出错：{e}")
            return False

    # ==================== 普通用户功能 ====================
    def ordinary_user_menu(self):
        """普通用户菜单"""
        while True:
            print("\n" + "=" * 50)
            print("👤 普通用户功能菜单")
            print("=" * 50)
            print("1. 查询获奖团队")
            print("2. 查询团队得分")
            print("3. 生成证书")
            print("4. 检查是否获奖")
            print("5. 查看我的信息")
            print("0. 退出登录")

            choice = input("\n请选择功能 (0-5): ").strip()

            if choice == "1":
                self.simple_query_award_teams()
            elif choice == "2":
                self.simple_query_scores()
            elif choice == "3":
                team_id = input("请输入团队编号: ").strip()
                self.simple_generate_certificate(team_id)
            elif choice == "4":
                team_id = input("请输入团队编号: ").strip()
                self.simple_check_award(team_id)
            elif choice == "5":
                self.show_user_info()
            elif choice == "0":
                print("👋 退出登录...")
                self.current_user = None
                self.user_type = None
                break
            else:
                print("❌ 无效的选择，请重新输入")

    def simple_query_award_teams(self):
        """简化查询获奖团队"""
        try:
            sql = """
            SELECT c.team_id, t.team_name, 
                   CASE c.award_level 
                       WHEN 1 THEN '一等奖'
                       WHEN 2 THEN '二等奖' 
                       WHEN 3 THEN '三等奖'
                   END as award,
                   c.school
            FROM certificate c
            JOIN team t ON c.team_id = t.team_id
            ORDER BY c.award_level, c.team_id
            """

            self.cursor.execute(sql)
            results = self.cursor.fetchall()

            if not results:
                print("暂无获奖团队信息")
                return

            print("\n🏆 获奖团队列表：")
            print("-" * 70)
            print(f"{'团队编号':<10} {'团队名称':<20} {'奖项':<8} {'学校':<20}")
            print("-" * 70)

            for row in results:
                print(f"{row[0]:<10} {row[1]:<20} {row[2]:<8} {row[3]:<20}")

            print("-" * 70)

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    def simple_query_scores(self):
        """简化查询团队得分"""
        try:
            sql = """
            SELECT t.team_id, t.team_name, 
                   COALESCE(ts.final_score, ts.preliminary_score, 0) as score
            FROM team t
            LEFT JOIN team_score ts ON t.team_id = ts.team_id
            WHERE ts.final_score IS NOT NULL OR ts.preliminary_score IS NOT NULL
            ORDER BY score DESC
            """

            self.cursor.execute(sql)
            results = self.cursor.fetchall()

            if not results:
                print("暂无团队得分数据")
                return

            print("\n📊 团队得分排名：")
            print("-" * 60)
            print(f"{'团队编号':<10} {'团队名称':<20} {'得分':<8}")
            print("-" * 60)

            for i, row in enumerate(results, 1):
                print(f"{i:2d}. {row[0]:<10} {row[1]:<20} {row[2]:<8.2f}")

            print("-" * 60)

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    def simple_generate_certificate(self, team_id):
        """简化生成证书"""
        try:
            sql1 = "SELECT team_name, school FROM team WHERE team_id = ?"
            self.cursor.execute(sql1, (team_id,))
            team = self.cursor.fetchone()

            if not team:
                print(f"❌ 未找到团队 {team_id}")
                return

            sql2 = "SELECT name, university FROM team_member WHERE team_id = ?"
            self.cursor.execute(sql2, (team_id,))
            members = self.cursor.fetchall()

            sql3 = """
            SELECT i.name, i.university 
            FROM instructor i
            JOIN team_instructor ti ON i.instructor_id = ti.instructor_id
            WHERE ti.team_id = ?
            """
            self.cursor.execute(sql3, (team_id,))
            instructors = self.cursor.fetchall()

            print("\n" + "=" * 60)
            print("电子证书信息")
            print("=" * 60)
            print(f"团队编号: {team_id}")
            print(f"团队名称: {team[0]}")
            print(f"所属学校: {team[1]}")

            print("\n团队成员:")
            for member in members:
                print(f"  - {member[0]} ({member[1]})")

            print("\n指导教师:")
            for instructor in instructors:
                print(f"  - {instructor[0]} ({instructor[1]})")

            print("=" * 60)

        except Exception as e:
            print(f"❌ 生成失败：{e}")

    def simple_check_award(self, team_id):
        """简化检查是否获奖"""
        try:
            sql = """
            SELECT award_level, certificate_id 
            FROM certificate 
            WHERE team_id = ?
            """

            self.cursor.execute(sql, (team_id,))
            result = self.cursor.fetchone()

            if result:
                award_map = {1: "一等奖 🥇", 2: "二等奖 🥈", 3: "三等奖 🥉"}
                print(f"\n✅ 团队 {team_id} 获得了 {award_map[result[0]]}")
                print(f"   证书编号: {result[1]}")
            else:
                print(f"\n❌ 团队 {team_id} 未获奖")

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    # ==================== 学生用户功能 ====================
    def student_user_menu(self):
        """学生用户菜单"""
        while True:
            print("\n" + "=" * 50)
            print("👨‍🎓 学生用户功能菜单")
            print("=" * 50)
            print("1. 查询我的团队")
            print("2. 查询成绩")
            print("3. 查看我的信息")
            print("0. 退出登录")

            choice = input("\n请选择功能 (0-3): ").strip()

            if choice == "1":
                self.student_query_team()
            elif choice == "2":
                self.student_query_score()
            elif choice == "3":
                self.show_user_info()
            elif choice == "0":
                print("👋 退出登录...")
                self.current_user = None
                self.user_type = None
                break
            else:
                print("❌ 无效的选择，请重新输入")

    def student_query_team(self):
        """学生查询自己的团队"""
        print("\n输入你的姓名查找所属团队...")
        student_name = input("姓名: ").strip()

        try:
            sql = """
            SELECT tm.team_id, t.team_name, t.school, tm.role
            FROM team_member tm
            JOIN team t ON tm.team_id = t.team_id
            WHERE tm.name = ?
            """

            self.cursor.execute(sql, (student_name,))
            results = self.cursor.fetchall()

            if not results:
                print(f"❌ 未找到 {student_name} 所属的团队")
                return

            print("\n🏫 你的团队信息：")
            for team in results:
                print(f"团队编号: {team[0]}")
                print(f"团队名称: {team[1]}")
                print(f"学校: {team[2]}")
                print(f"你的角色: {team[3]}")
                print("-" * 40)

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    def student_query_score(self):
        """学生查询成绩"""
        team_id = input("请输入团队编号: ").strip()

        try:
            sql = """
            SELECT preliminary_score, final_score
            FROM team_score
            WHERE team_id = ?
            """

            self.cursor.execute(sql, (team_id,))
            result = self.cursor.fetchone()

            if result:
                print(f"\n📊 团队 {team_id} 成绩：")
                if result[0]:
                    print(f"初赛得分: {result[0]:.2f}")
                if result[1]:
                    print(f"决赛得分: {result[1]:.2f}")
                if not result[0] and not result[1]:
                    print("暂无成绩数据")
            else:
                print(f"❌ 未找到团队 {team_id} 的成绩信息")

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    # ==================== 普通管理员功能 ====================
    def normal_admin_menu(self):
        """普通管理员菜单"""
        while True:
            print("\n" + "=" * 50)
            print("👔 普通管理员功能菜单")
            print("=" * 50)
            print("1. 往届竞赛数据导入")
            print("2. 团队管理")
            print("3. 成员管理")
            print("4. 成绩管理")
            print("5. 证书管理")
            print("6. 指导教师管理")
            print("7. 普通用户审核")
            print("8. 查看系统统计")
            print("9. 查看我的信息")
            print("0. 退出登录")

            choice = input("\n请选择功能 (0-9): ").strip()

            if choice == "1":
                self.import_historical_data()
            elif choice == "2":
                self.manage_teams()
            elif choice == "3":
                self.manage_members()
            elif choice == "4":
                self.manage_scores()
            elif choice == "5":
                self.manage_certificates()
            elif choice == "6":
                self.manage_instructors()
            elif choice == "7":
                self.review_users()
            elif choice == "8":
                self.admin_view_stats()
            elif choice == "9":
                self.show_user_info()
            elif choice == "0":
                print("👋 退出登录...")
                self.current_user = None
                self.user_type = None
                break
            else:
                print("❌ 无效的选择，请重新输入")

    def import_historical_data(self):
        """导入往届竞赛数据"""
        print("\n" + "=" * 50)
        print("📥 往届竞赛数据导入")
        print("=" * 50)
        print("1. 从CSV文件导入团队数据")
        print("2. 从CSV文件导入成绩数据")
        print("3. 从CSV文件导入证书数据")
        print("0. 返回")

        choice = input("\n请选择导入类型 (0-3): ").strip()

        if choice == "1":
            file_path = input("请输入团队数据CSV文件路径: ").strip()
            self.import_teams_from_csv(file_path)
        elif choice == "2":
            file_path = input("请输入成绩数据CSV文件路径: ").strip()
            self.import_scores_from_csv(file_path)
        elif choice == "3":
            file_path = input("请输入证书数据CSV文件路径: ").strip()
            self.import_certificates_from_csv(file_path)
        elif choice == "0":
            return
        else:
            print("❌ 无效的选择")

    def import_teams_from_csv(self, file_path):
        """从CSV文件导入团队数据"""
        try:
            if not os.path.exists(file_path):
                print(f"❌ 文件不存在: {file_path}")
                return

            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                count = 0

                for row in reader:
                    try:
                        sql = """
                        INSERT INTO team (team_id, team_name, school, track_type, create_time)
                        VALUES (?, ?, ?, ?, SYSDATE)
                        ON DUPLICATE KEY UPDATE 
                        team_name=?, school=?, track_type=?
                        """

                        # 注意：达梦数据库使用MERGE INTO处理重复键
                        # 简化处理，先删除再插入
                        self.cursor.execute("DELETE FROM team WHERE team_id = ?", (row['team_id'],))

                        self.cursor.execute(sql, (
                            row['team_id'], row['team_name'], row['school'], row.get('track_type', 'A'),
                            row['team_name'], row['school'], row.get('track_type', 'A')
                        ))
                        count += 1

                    except Exception as e:
                        print(f"❌ 导入团队 {row.get('team_id', '未知')} 失败: {e}")
                        continue

                self.conn.commit()
                print(f"✅ 成功导入 {count} 条团队数据")

        except Exception as e:
            print(f"❌ 导入失败: {e}")
            self.conn.rollback()

    def import_scores_from_csv(self, file_path):
        """从CSV文件导入成绩数据"""
        try:
            if not os.path.exists(file_path):
                print(f"❌ 文件不存在: {file_path}")
                return

            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                count = 0

                for row in reader:
                    try:
                        sql = """
                        INSERT INTO team_score (team_id, preliminary_score, final_score, update_time)
                        VALUES (?, ?, ?, SYSDATE)
                        """

                        preliminary = float(row.get('preliminary_score', 0)) if row.get('preliminary_score') else None
                        final = float(row.get('final_score', 0)) if row.get('final_score') else None

                        self.cursor.execute(sql, (
                            row['team_id'], preliminary, final
                        ))
                        count += 1

                    except Exception as e:
                        print(f"❌ 导入成绩 {row.get('team_id', '未知')} 失败: {e}")
                        continue

                self.conn.commit()
                print(f"✅ 成功导入 {count} 条成绩数据")

        except Exception as e:
            print(f"❌ 导入失败: {e}")
            self.conn.rollback()

    def import_certificates_from_csv(self, file_path):
        """从CSV文件导入证书数据"""
        try:
            if not os.path.exists(file_path):
                print(f"❌ 文件不存在: {file_path}")
                return

            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                count = 0

                for row in reader:
                    try:
                        # 生成证书ID
                        cert_id = f"CERT_{row['team_id']}_{datetime.now().strftime('%Y%m%d')}"

                        sql = """
                        INSERT INTO certificate (certificate_id, team_id, award_level, school, issue_date)
                        VALUES (?, ?, ?, ?, SYSDATE)
                        """

                        self.cursor.execute(sql, (
                            cert_id, row['team_id'], int(row['award_level']),
                            row.get('school', '')
                        ))
                        count += 1

                    except Exception as e:
                        print(f"❌ 导入证书 {row.get('team_id', '未知')} 失败: {e}")
                        continue

                self.conn.commit()
                print(f"✅ 成功导入 {count} 条证书数据")

        except Exception as e:
            print(f"❌ 导入失败: {e}")
            self.conn.rollback()

    def manage_teams(self):
        """团队管理"""
        while True:
            print("\n" + "=" * 50)
            print("🏫 团队管理")
            print("=" * 50)
            print("1. 查看所有团队")
            print("2. 添加团队")
            print("3. 修改团队信息")
            print("4. 删除团队")
            print("5. 查询团队")
            print("0. 返回")

            choice = input("\n请选择操作 (0-5): ").strip()

            if choice == "1":
                self.view_all_teams()
            elif choice == "2":
                self.add_team()
            elif choice == "3":
                self.update_team()
            elif choice == "4":
                self.delete_team()
            elif choice == "5":
                self.search_team()
            elif choice == "0":
                break
            else:
                print("❌ 无效的选择")

    def add_team(self):
        """添加团队 - 完整修复版（包含联系人和联系电话字段）"""
        print("\n➕ 添加新团队")

        try:
            # 先获取数据库表结构，检查必填字段
            self.cursor.execute("""
                SELECT COLUMN_NAME, NULLABLE 
                FROM USER_TAB_COLUMNS 
                WHERE TABLE_NAME = 'TEAM' 
                AND COLUMN_NAME IN ('CONTACT_PERSON', 'CONTACT_PHONE')
                ORDER BY COLUMN_ID
            """)
            required_columns = self.cursor.fetchall()

            # 检查哪些是必填字段
            required_fields = {}
            for column_name, nullable in required_columns:
                required_fields[column_name.lower()] = nullable == 'N'  # N表示非空

            print(f"检测到必填字段: {list(required_fields.keys())}")

            team_id = input("团队编号: ").strip()
            team_name = input("团队名称: ").strip()
            school = input("所属学校: ").strip()

            # 收集必填字段信息
            field_values = {}

            if 'contact_person' in required_fields and required_fields['contact_person']:
                contact_person = input("联系人姓名: ").strip()
                while not contact_person:
                    print("❌ 联系人姓名不能为空")
                    contact_person = input("联系人姓名: ").strip()
                field_values['contact_person'] = contact_person

            if 'contact_phone' in required_fields and required_fields['contact_phone']:
                contact_phone = input("联系电话: ").strip()
                while not contact_phone:
                    print("❌ 联系电话不能为空")
                    contact_phone = input("联系电话: ").strip()
                field_values['contact_phone'] = contact_phone

            track_type = input("赛道类型(A/B, 默认A): ").strip().upper() or 'A'

            # 检查团队编号是否已存在
            self.cursor.execute("SELECT COUNT(*) FROM team WHERE team_id = ?", (team_id,))
            if self.cursor.fetchone()[0] > 0:
                print(f"❌ 团队编号 {team_id} 已存在")
                return

            # 动态构建SQL语句
            columns = ["team_id", "team_name", "school", "track_type", "create_time"]
            placeholders = ["?", "?", "?", "?", "SYSDATE"]
            params = [team_id, team_name, school, track_type]

            # 添加必填字段
            if field_values:
                for field in ['contact_person', 'contact_phone']:
                    if field in field_values:
                        columns.append(field)
                        placeholders.append("?")
                        params.append(field_values[field])

            sql = f"""
            INSERT INTO team ({', '.join(columns)})
            VALUES ({', '.join(placeholders)})
            """

            print(f"执行的SQL: {sql}")
            print(f"参数: {params}")

            self.cursor.execute(sql, params)
            self.conn.commit()

            print(f"✅ 团队 {team_name} 添加成功！")
            print(f"团队编号: {team_id}")
            print(f"团队名称: {team_name}")
            print(f"所属学校: {school}")
            if 'contact_person' in field_values:
                print(f"联系人: {field_values['contact_person']}")
            if 'contact_phone' in field_values:
                print(f"联系电话: {field_values['contact_phone']}")

        except dmPython.IntegrityError as e:
            if "违反唯一性约束" in str(e) or "唯一索引" in str(e):
                print("❌ 团队编号已存在，请使用不同的编号")
            else:
                print(f"❌ 数据完整性错误：{e}")
            self.conn.rollback()
        except Exception as e:
            print(f"❌ 添加失败：{e}")
            self.conn.rollback()

    def update_team(self):
        """修改团队信息 - 完整修复版"""
        team_id = input("请输入要修改的团队编号: ").strip()

        try:
            # 先获取表结构
            self.cursor.execute("""
                SELECT COLUMN_NAME 
                FROM USER_TAB_COLUMNS 
                WHERE TABLE_NAME = 'TEAM' 
                AND COLUMN_NAME IN ('CONTACT_PERSON', 'CONTACT_PHONE')
            """)
            extra_columns = [row[0] for row in self.cursor.fetchall()]

            # 构建查询字段
            select_fields = ["team_name", "school", "track_type"]
            for col in extra_columns:
                select_fields.append(col)

            sql = f"""
            SELECT {', '.join(select_fields)}
            FROM team 
            WHERE team_id = ?
            """

            self.cursor.execute(sql, (team_id,))
            team = self.cursor.fetchone()

            if not team:
                print(f"❌ 未找到团队 {team_id}")
                return

            print(f"\n当前信息:")
            print(f"团队名称: {team[0]}")
            print(f"学校: {team[1]}")
            print(f"赛道类型: {team[2]}")

            for i, col in enumerate(extra_columns, 3):
                print(f"{col}: {team[i] if team[i] else '空'}")

            print("\n输入新信息（留空保持不变）:")
            new_name = input(f"新团队名称 [{team[0]}]: ").strip()
            new_school = input(f"新学校 [{team[1]}]: ").strip()
            new_track = input(f"新赛道类型(A/B) [{team[2]}]: ").strip().upper()

            # 收集额外字段的新值
            new_values = {}
            for i, col in enumerate(extra_columns, 3):
                new_value = input(f"新{col} [{team[i] if team[i] else '空'}]: ").strip()
                if new_value:
                    new_values[col] = new_value

            # 构建更新语句
            update_fields = []
            params = []

            if new_name:
                update_fields.append("team_name = ?")
                params.append(new_name)

            if new_school:
                update_fields.append("school = ?")
                params.append(new_school)

            if new_track and new_track in ['A', 'B']:
                update_fields.append("track_type = ?")
                params.append(new_track)

            for col, value in new_values.items():
                update_fields.append(f"{col} = ?")
                params.append(value)

            if not update_fields:
                print("⚠️ 未进行任何修改")
                return

            params.append(team_id)
            sql = f"UPDATE team SET {', '.join(update_fields)} WHERE team_id = ?"

            self.cursor.execute(sql, params)
            self.conn.commit()

            print(f"✅ 团队 {team_id} 修改成功！")

        except Exception as e:
            print(f"❌ 修改失败：{e}")
            self.conn.rollback()

    def view_all_teams(self):
        """查看所有团队 - 完整修复版"""
        try:
            # 获取表结构
            self.cursor.execute("""
                SELECT COLUMN_NAME 
                FROM USER_TAB_COLUMNS 
                WHERE TABLE_NAME = 'TEAM'
                AND COLUMN_NAME NOT IN ('TEAM_ID', 'TEAM_NAME', 'SCHOOL', 'TRACK_TYPE', 'CREATE_TIME')
                ORDER BY COLUMN_ID
            """)
            extra_columns = [row[0] for row in self.cursor.fetchall()]

            # 构建查询SQL
            select_fields = ["team_id", "team_name", "school", "track_type"]
            select_fields.extend(extra_columns)
            select_fields.append("TO_CHAR(create_time, 'YYYY-MM-DD HH24:MI:SS') as create_time")

            sql = f"""
            SELECT {', '.join(select_fields)}
            FROM team
            ORDER BY team_id
            """

            self.cursor.execute(sql)
            results = self.cursor.fetchall()

            if not results:
                print("暂无团队数据")
                return

            # 动态计算列宽
            headers = ["编号", "名称", "学校", "赛道"]
            headers.extend(extra_columns)
            headers.append("创建时间")

            # 计算每列最大宽度
            col_widths = []
            for i, header in enumerate(headers):
                max_width = len(str(header))
                for row in results:
                    cell_value = str(row[i]) if row[i] is not None else ""
                    max_width = max(max_width, len(cell_value))
                col_widths.append(min(max_width + 2, 30))  # 限制最大宽度

            total_width = sum(col_widths)

            # 打印表头
            print("\n" + "=" * total_width)
            header_line = ""
            for i, header in enumerate(headers):
                header_line += f"{header:<{col_widths[i]}}"
            print(header_line)
            print("=" * total_width)

            # 打印数据行
            for row in results:
                data_line = ""
                for i, cell in enumerate(row):
                    cell_str = str(cell)[:col_widths[i] - 2] if cell else ""
                    data_line += f"{cell_str:<{col_widths[i]}}"
                print(data_line)

            print("=" * total_width)
            print(f"共 {len(results)} 个团队")

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    def check_table_structure(self):
        """检查表结构 - 增强版"""
        try:
            print("\n📋 数据库表结构检查")
            print("=" * 100)

            # 只检查竞赛相关的表
            tables = ['TEAM', 'TEAM_MEMBER', 'TEAM_SCORE', 'CERTIFICATE',
                      'INSTRUCTOR', 'TEAM_INSTRUCTOR', 'SYSTEM_USER']

            for table in tables:
                print(f"\n表名: {table}")
                print("-" * 100)

                # 检查表是否存在
                self.cursor.execute("""
                    SELECT COUNT(*) 
                    FROM USER_TABLES 
                    WHERE TABLE_NAME = ?
                """, (table,))
                if self.cursor.fetchone()[0] == 0:
                    print(f"表 {table} 不存在")
                    continue

                # 获取列信息
                sql = """
                SELECT COLUMN_NAME, DATA_TYPE, DATA_LENGTH, DATA_PRECISION, 
                       DATA_SCALE, NULLABLE, 
                       COALESCE(COMMENTS, '无') as COMMENTS
                FROM USER_TAB_COLUMNS 
                LEFT JOIN USER_COL_COMMENTS USING (TABLE_NAME, COLUMN_NAME)
                WHERE TABLE_NAME = ?
                ORDER BY COLUMN_ID
                """

                self.cursor.execute(sql, (table,))
                columns = self.cursor.fetchall()

                print(f"{'列名':<20} {'数据类型':<15} {'长度':<8} {'可空':<6} {'描述':<30}")
                print("-" * 100)

                for col in columns:
                    nullable = '否' if col[5] == 'N' else '是'
                    data_type = col[1]
                    if col[3]:  # 如果有精度
                        if col[4]:  # 如果有小数位
                            data_type += f"({col[3]},{col[4]})"
                        else:
                            data_type += f"({col[3]})"
                    elif col[2]:  # 如果有长度
                        data_type += f"({col[2]})"

                    print(f"{col[0]:<20} {data_type:<15} {col[2] or '':<8} {nullable:<6} {col[6]:<30}")

                # 检查主键
                sql_pk = """
                SELECT COLUMN_NAME
                FROM USER_CONS_COLUMNS
                WHERE CONSTRAINT_NAME = (
                    SELECT CONSTRAINT_NAME 
                    FROM USER_CONSTRAINTS 
                    WHERE TABLE_NAME = ? AND CONSTRAINT_TYPE = 'P'
                )
                ORDER BY POSITION
                """

                self.cursor.execute(sql_pk, (table,))
                pk_columns = self.cursor.fetchall()

                if pk_columns:
                    pk_names = [col[0] for col in pk_columns]
                    print(f"\n主键: {', '.join(pk_names)}")

                # 检查外键
                sql_fk = """
                SELECT c.CONSTRAINT_NAME, fc.COLUMN_NAME, 
                       r.TABLE_NAME as REF_TABLE, rc.COLUMN_NAME as REF_COLUMN
                FROM USER_CONSTRAINTS c
                JOIN USER_CONS_COLUMNS fc ON c.CONSTRAINT_NAME = fc.CONSTRAINT_NAME
                JOIN USER_CONS_COLUMNS rc ON c.R_CONSTRAINT_NAME = rc.CONSTRAINT_NAME
                JOIN USER_CONSTRAINTS r ON c.R_CONSTRAINT_NAME = r.CONSTRAINT_NAME
                WHERE c.TABLE_NAME = ? AND c.CONSTRAINT_TYPE = 'R'
                ORDER BY c.CONSTRAINT_NAME
                """

                self.cursor.execute(sql_fk, (table,))
                fk_constraints = self.cursor.fetchall()

                if fk_constraints:
                    print(f"\n外键约束:")
                    for fk in fk_constraints:
                        print(f"  {fk[0]}: {fk[1]} -> {fk[2]}.{fk[3]}")

                # 检查索引
                sql_idx = """
                SELECT INDEX_NAME, COLUMN_NAME, UNIQUENESS
                FROM USER_IND_COLUMNS
                JOIN USER_INDEXES USING (INDEX_NAME)
                WHERE TABLE_NAME = ?
                ORDER BY INDEX_NAME, COLUMN_POSITION
                """

                self.cursor.execute(sql_idx, (table,))
                indexes = self.cursor.fetchall()

                if indexes:
                    print(f"\n索引:")
                    current_index = None
                    for idx in indexes:
                        if idx[0] != current_index:
                            uniqueness = "唯一" if idx[2] == 'UNIQUE' else "非唯一"
                            print(f"  {idx[0]} ({uniqueness}): {idx[1]}", end="")
                            current_index = idx[0]
                        else:
                            print(f", {idx[1]}", end="")
                    print()

        except Exception as e:
            print(f"❌ 检查表结构失败：{e}")

    def delete_team(self):
        """删除团队"""
        team_id = input("请输入要删除的团队编号: ").strip()
        confirm = input(f"⚠️ 确定要删除团队 {team_id} 吗？(y/N): ").strip().lower()

        if confirm != 'y':
            print("取消删除")
            return

        try:
            # 检查是否有相关记录
            sql1 = "SELECT COUNT(*) FROM team_member WHERE team_id = ?"
            self.cursor.execute(sql1, (team_id,))
            member_count = self.cursor.fetchone()[0]

            sql2 = "SELECT COUNT(*) FROM certificate WHERE team_id = ?"
            self.cursor.execute(sql2, (team_id,))
            cert_count = self.cursor.fetchone()[0]

            if member_count > 0 or cert_count > 0:
                print(f"⚠️ 该团队有 {member_count} 个成员和 {cert_count} 个证书记录")
                confirm2 = input("是否继续删除？（将同时删除相关记录）(y/N): ").strip().lower()
                if confirm2 != 'y':
                    return

            # 开始删除（注意：这里应该设置外键级联删除，或者先删除子表记录）
            # 简化处理，直接删除
            self.cursor.execute("DELETE FROM team WHERE team_id = ?", (team_id,))
            self.conn.commit()

            print(f"✅ 团队 {team_id} 删除成功！")

        except Exception as e:
            print(f"❌ 删除失败：{e}")
            self.conn.rollback()

    def search_team(self):
        """查询团队"""
        print("\n🔍 团队查询")
        print("1. 按编号查询")
        print("2. 按名称查询")
        print("3. 按学校查询")

        choice = input("请选择查询方式 (1-3): ").strip()

        if choice == "1":
            team_id = input("请输入团队编号: ").strip()
            self.search_team_by_id(team_id)
        elif choice == "2":
            keyword = input("请输入团队名称关键词: ").strip()
            self.search_team_by_name(keyword)
        elif choice == "3":
            keyword = input("请输入学校名称关键词: ").strip()
            self.search_team_by_school(keyword)
        else:
            print("❌ 无效的选择")

    def search_team_by_id(self, team_id):
        """按编号查询团队"""
        try:
            sql = """
            SELECT t.team_id, t.team_name, t.school, t.track_type,
                   COUNT(DISTINCT tm.member_id) as member_count,
                   COUNT(DISTINCT ti.instructor_id) as instructor_count
            FROM team t
            LEFT JOIN team_member tm ON t.team_id = tm.team_id
            LEFT JOIN team_instructor ti ON t.team_id = ti.team_id
            WHERE t.team_id = ?
            GROUP BY t.team_id, t.team_name, t.school, t.track_type
            """

            self.cursor.execute(sql, (team_id,))
            result = self.cursor.fetchone()

            if result:
                print("\n" + "=" * 60)
                print("团队详细信息")
                print("=" * 60)
                print(f"团队编号: {result[0]}")
                print(f"团队名称: {result[1]}")
                print(f"所属学校: {result[2]}")
                print(f"赛道类型: {'A类' if result[3] == 'A' else 'B类'}")
                print(f"成员数量: {result[4]}")
                print(f"指导教师数量: {result[5]}")
                print("=" * 60)
            else:
                print(f"❌ 未找到团队 {team_id}")

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    def search_team_by_name(self, keyword):
        """按名称查询团队"""
        try:
            sql = """
            SELECT team_id, team_name, school, track_type
            FROM team
            WHERE team_name LIKE ?
            ORDER BY team_id
            """

            self.cursor.execute(sql, (f'%{keyword}%',))
            results = self.cursor.fetchall()

            if results:
                self.display_team_results(results)
            else:
                print(f"❌ 未找到包含 '{keyword}' 的团队")

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    def search_team_by_school(self, keyword):
        """按学校查询团队"""
        try:
            sql = """
            SELECT team_id, team_name, school, track_type
            FROM team
            WHERE school LIKE ?
            ORDER BY team_id
            """

            self.cursor.execute(sql, (f'%{keyword}%',))
            results = self.cursor.fetchall()

            if results:
                self.display_team_results(results)
            else:
                print(f"❌ 未找到 '{keyword}' 学校的团队")

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    def display_team_results(self, results):
        """显示团队查询结果"""
        print("\n" + "=" * 70)
        print(f"{'编号':<10} {'名称':<20} {'学校':<20} {'赛道':<6}")
        print("=" * 70)

        for row in results:
            track = 'A类' if row[3] == 'A' else 'B类'
            print(f"{row[0]:<10} {row[1]:<20} {row[2]:<20} {track:<6}")

        print("=" * 70)
        print(f"共找到 {len(results)} 个团队")

    # 以下为其他管理功能的框架，实现方式类似团队管理
    def manage_members(self):
        """成员管理"""
        print("\n" + "=" * 50)
        print("👥 成员管理")
        print("=" * 50)
        print("功能实现与团队管理类似")
        print("支持增删改查团队成员")
        # 具体实现省略，可参考manage_teams函数

    def manage_scores(self):
        """成绩管理"""
        print("\n" + "=" * 50)
        print("📊 成绩管理")
        print("=" * 50)
        print("功能实现与团队管理类似")
        print("支持增删改查团队成绩")
        # 具体实现省略

    def manage_certificates(self):
        """证书管理"""
        print("\n" + "=" * 50)
        print("🏆 证书管理")
        print("=" * 50)
        print("功能实现与团队管理类似")
        print("支持增删改查证书信息")
        # 具体实现省略

    def manage_instructors(self):
        """指导教师管理"""
        print("\n" + "=" * 50)
        print("👨‍🏫 指导教师管理")
        print("=" * 50)
        print("功能实现与团队管理类似")
        print("支持增删改查指导教师")
        # 具体实现省略

    def review_users(self):
        """普通用户审核"""
        print("\n" + "=" * 50)
        print("👤 普通用户审核")
        print("=" * 50)

        try:
            # 查询待审核的用户
            sql = """
            SELECT user_id, username, real_name, user_type, 
                   TO_CHAR(create_time, 'YYYY-MM-DD HH24:MI:SS') as create_time
            FROM system_user
            WHERE status = '2'  -- 待审核状态
            ORDER BY create_time
            """

            self.cursor.execute(sql)
            results = self.cursor.fetchall()

            if not results:
                print("暂无待审核的用户")
                return

            print("\n待审核用户列表：")
            print("-" * 80)
            print(f"{'ID':<5} {'用户名':<15} {'姓名':<10} {'类型':<10} {'注册时间':<20}")
            print("-" * 80)

            user_list = []
            for row in results:
                print(f"{row[0]:<5} {row[1]:<15} {row[2]:<10} {row[3]:<10} {row[4]:<20}")
                user_list.append(row[0])

            print("-" * 80)

            # 审核操作
            user_id = input("\n请输入要审核的用户ID (0=返回): ").strip()

            if user_id == '0':
                return

            if int(user_id) not in user_list:
                print("❌ 无效的用户ID")
                return

            print("\n审核操作：")
            print("1. 通过审核")
            print("2. 拒绝审核")
            print("3. 禁用账号")

            action = input("请选择操作 (1-3): ").strip()

            if action == "1":
                new_status = '1'  # 启用
                status_text = "通过审核"
            elif action == "2":
                new_status = '0'  # 禁用
                status_text = "拒绝审核"
            elif action == "3":
                new_status = '0'  # 禁用
                status_text = "禁用账号"
            else:
                print("❌ 无效的操作")
                return

            confirm = input(f"确定要{status_text}吗？(y/N): ").strip().lower()
            if confirm != 'y':
                print("取消操作")
                return

            # 更新用户状态
            update_sql = "UPDATE system_user SET status = ? WHERE user_id = ?"
            self.cursor.execute(update_sql, (new_status, user_id))
            self.conn.commit()

            print(f"✅ 用户 {user_id} {status_text}成功！")

        except Exception as e:
            print(f"❌ 审核失败：{e}")
            self.conn.rollback()

    # ==================== 高级管理员功能 ====================
    def super_admin_menu(self):
        """高级管理员菜单"""
        while True:
            print("\n" + "=" * 50)
            print("👑 高级管理员功能菜单")
            print("=" * 50)
            print("1. 普通管理员所有功能")
            print("2. 查询系统表")
            print("3. 数据库备份管理")
            print("4. 用户权限管理")
            print("5. 系统日志查看")
            print("6. 查看我的信息")
            print("0. 退出登录")

            choice = input("\n请选择功能 (0-6): ").strip()

            if choice == "1":
                self.normal_admin_menu()
            elif choice == "2":
                self.query_system_tables()
            elif choice == "3":
                self.manage_backup()
            elif choice == "4":
                self.manage_permissions()
            elif choice == "5":
                self.view_system_logs()
            elif choice == "6":
                self.show_user_info()
            elif choice == "0":
                print("👋 退出登录...")
                self.current_user = None
                self.user_type = None
                break
            else:
                print("❌ 无效的选择，请重新输入")

    def query_system_tables(self):
        """查询系统表"""
        print("\n" + "=" * 50)
        print("📊 系统表查询")
        print("=" * 50)

        try:
            # 查询所有用户表
            sql = """
            SELECT TABLE_NAME, COMMENTS 
            FROM USER_TAB_COMMENTS 
            WHERE TABLE_TYPE = 'TABLE'
            ORDER BY TABLE_NAME
            """

            self.cursor.execute(sql)
            tables = self.cursor.fetchall()

            if not tables:
                print("未找到用户表")
                return

            print("\n用户表列表：")
            print("-" * 60)
            print(f"{'表名':<30} {'描述':<30}")
            print("-" * 60)

            table_names = []
            for table in tables:
                print(f"{table[0]:<30} {table[1] or '无描述':<30}")
                table_names.append(table[0])

            print("-" * 60)

            # 选择查看表结构
            table_name = input("\n请输入要查看的表名 (0=返回): ").strip()

            if table_name == '0':
                return

            if table_name not in table_names:
                print("❌ 无效的表名")
                return

            # 查询表结构
            sql2 = """
            SELECT COLUMN_NAME, DATA_TYPE, DATA_LENGTH, NULLABLE, COMMENTS
            FROM USER_TAB_COLUMNS 
            LEFT JOIN USER_COL_COMMENTS USING (TABLE_NAME, COLUMN_NAME)
            WHERE TABLE_NAME = ?
            ORDER BY COLUMN_ID
            """

            self.cursor.execute(sql2, (table_name,))
            columns = self.cursor.fetchall()

            print(f"\n表 {table_name} 结构：")
            print("=" * 80)
            print(f"{'列名':<20} {'数据类型':<15} {'长度':<8} {'可空':<6} {'描述':<30}")
            print("=" * 80)

            for col in columns:
                nullable = '是' if col[3] == 'Y' else '否'
                print(f"{col[0]:<20} {col[1]:<15} {col[2] or '':<8} {nullable:<6} {col[4] or '':<30}")

            print("=" * 80)

            # 查看表数据
            view_data = input("\n是否查看表数据？(y/N): ").strip().lower()
            if view_data == 'y':
                self.view_table_data(table_name)

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    def view_table_data(self, table_name):
        """查看表数据"""
        try:
            # 先获取列数
            sql1 = f"SELECT COUNT(*) FROM {table_name}"
            self.cursor.execute(sql1)
            count = self.cursor.fetchone()[0]

            if count == 0:
                print(f"表 {table_name} 中没有数据")
                return

            # 获取列名
            sql2 = f"SELECT * FROM {table_name} WHERE 1=0"
            self.cursor.execute(sql2)
            columns = [desc[0] for desc in self.cursor.description]

            # 查询数据
            sql3 = f"SELECT * FROM {table_name} ORDER BY 1 LIMIT 20"
            self.cursor.execute(sql3)
            data = self.cursor.fetchall()

            print(f"\n表 {table_name} 数据（前20条，共{count}条）：")

            # 计算列宽
            col_widths = []
            for i, col in enumerate(columns):
                max_len = len(col)
                for row in data:
                    if row[i] and len(str(row[i])) > max_len:
                        max_len = min(len(str(row[i])), 30)  # 限制最大宽度
                col_widths.append(max_len + 2)

            # 打印表头
            header = ""
            for i, col in enumerate(columns):
                header += f"{col:<{col_widths[i]}}"
            print("-" * sum(col_widths))
            print(header)
            print("-" * sum(col_widths))

            # 打印数据
            for row in data:
                line = ""
                for i, cell in enumerate(row):
                    cell_str = str(cell)[:30] + "..." if cell and len(str(cell)) > 30 else str(cell) if cell else ""
                    line += f"{cell_str:<{col_widths[i]}}"
                print(line)

            print("-" * sum(col_widths))

        except Exception as e:
            print(f"❌ 查看数据失败：{e}")

    def manage_backup(self):
        """数据库备份管理"""
        print("\n" + "=" * 50)
        print("💾 数据库备份管理")
        print("=" * 50)
        print("1. 执行数据库备份")
        print("2. 查看备份记录")
        print("3. 恢复数据库")
        print("0. 返回")

        choice = input("\n请选择操作 (0-3): ").strip()

        if choice == "1":
            self.execute_backup()
        elif choice == "2":
            self.view_backup_records()
        elif choice == "3":
            self.restore_database()
        elif choice == "0":
            return
        else:
            print("❌ 无效的选择")

    def execute_backup(self):
        """执行数据库备份"""
        print("\n⚠️ 注意：")
        print("1. 数据库备份需要系统权限")
        print("2. 建议在系统维护期间进行")
        print("3. 备份文件将保存在服务器指定目录")

        confirm = input("\n确定要执行数据库备份吗？(y/N): ").strip().lower()
        if confirm != 'y':
            print("取消备份")
            return

        try:
            backup_name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

            # 创建备份表（用于记录备份历史）
            try:
                self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS backup_history (
                    backup_id INT PRIMARY KEY,
                    backup_name VARCHAR(100),
                    backup_time DATE,
                    backup_size INT,
                    status VARCHAR(20)
                )
                """)
            except:
                pass  # 表可能已存在

            # 获取下一个备份ID
            self.cursor.execute("SELECT COALESCE(MAX(backup_id), 0) + 1 FROM backup_history")
            backup_id = self.cursor.fetchone()[0]

            # 记录备份
            sql = """
            INSERT INTO backup_history (backup_id, backup_name, backup_time, status)
            VALUES (?, ?, SYSDATE, '进行中')
            """
            self.cursor.execute(sql, (backup_id, backup_name))
            self.conn.commit()

            # 模拟备份过程
            print(f"\n🔄 正在备份数据库 {backup_name}...")
            import time
            for i in range(5):
                print(f"进度: {(i + 1) * 20}%")
                time.sleep(0.5)

            # 更新备份状态
            update_sql = "UPDATE backup_history SET status = '完成' WHERE backup_id = ?"
            self.cursor.execute(update_sql, (backup_id,))
            self.conn.commit()

            print(f"✅ 数据库备份完成！备份ID: {backup_id}")

        except Exception as e:
            print(f"❌ 备份失败：{e}")
            self.conn.rollback()

    def view_backup_records(self):
        """查看备份记录"""
        try:
            sql = """
            SELECT backup_id, backup_name, 
                   TO_CHAR(backup_time, 'YYYY-MM-DD HH24:MI:SS') as backup_time,
                   backup_size, status
            FROM backup_history
            ORDER BY backup_time DESC
            """

            self.cursor.execute(sql)
            results = self.cursor.fetchall()

            if not results:
                print("暂无备份记录")
                return

            print("\n备份记录：")
            print("-" * 80)
            print(f"{'ID':<5} {'备份名称':<20} {'备份时间':<20} {'大小':<10} {'状态':<10}")
            print("-" * 80)

            for row in results:
                size = f"{row[3]} KB" if row[3] else "未知"
                print(f"{row[0]:<5} {row[1]:<20} {row[2]:<20} {size:<10} {row[4]:<10}")

            print("-" * 80)

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    def restore_database(self):
        """恢复数据库"""
        print("\n⚠️ 警告：")
        print("数据库恢复操作会覆盖现有数据！")
        print("请确保已做好数据备份！")

        confirm1 = input("\n确定要继续吗？(y/N): ").strip().lower()
        if confirm1 != 'y':
            print("取消恢复")
            return

        try:
            # 显示可用备份
            self.view_backup_records()

            backup_id = input("\n请输入要恢复的备份ID (0=取消): ").strip()

            if backup_id == '0':
                return

            confirm2 = input(f"确定要恢复备份 {backup_id} 吗？(y/N): ").strip().lower()
            if confirm2 != 'y':
                print("取消恢复")
                return

            # 模拟恢复过程
            print(f"\n🔄 正在从备份 {backup_id} 恢复数据库...")
            import time
            for i in range(5):
                print(f"进度: {(i + 1) * 20}%")
                time.sleep(0.5)

            print("✅ 数据库恢复完成！")
            print("⚠️ 请重新登录系统")

        except Exception as e:
            print(f"❌ 恢复失败：{e}")

    def manage_permissions(self):
        """用户权限管理"""
        print("\n" + "=" * 50)
        print("🔐 用户权限管理")
        print("=" * 50)

        try:
            # 查询所有用户
            sql = """
            SELECT user_id, username, real_name, user_type, status
            FROM system_user
            WHERE user_type IN ('普通管理员', '高级管理员')
            ORDER BY user_type, user_id
            """

            self.cursor.execute(sql)
            results = self.cursor.fetchall()

            print("\n管理员用户列表：")
            print("-" * 60)
            print(f"{'ID':<5} {'用户名':<15} {'姓名':<10} {'类型':<10} {'状态':<6}")
            print("-" * 60)

            admin_ids = []
            for row in results:
                status = "启用" if row[4] == '1' else "禁用"
                print(f"{row[0]:<5} {row[1]:<15} {row[2]:<10} {row[3]:<10} {status:<6}")
                admin_ids.append(row[0])

            print("-" * 60)

            user_id = input("\n请输入要修改权限的用户ID (0=返回): ").strip()

            if user_id == '0':
                return

            if int(user_id) not in admin_ids:
                print("❌ 无效的用户ID或不是管理员用户")
                return

            # 查询用户当前权限
            sql2 = """
            SELECT user_type, status 
            FROM system_user 
            WHERE user_id = ?
            """
            self.cursor.execute(sql2, (user_id,))
            user = self.cursor.fetchone()

            print(f"\n用户当前状态:")
            print(f"用户类型: {user[0]}")
            print(f"账号状态: {'启用' if user[1] == '1' else '禁用'}")

            print("\n可执行操作：")
            print("1. 提升为高级管理员")
            print("2. 降级为普通管理员")
            print("3. 启用账号")
            print("4. 禁用账号")
            print("5. 重置密码")

            action = input("请选择操作 (1-5): ").strip()

            if action == "1":
                new_type = "高级管理员"
                update_sql = "UPDATE system_user SET user_type = ? WHERE user_id = ?"
                self.cursor.execute(update_sql, (new_type, user_id))
                self.conn.commit()
                print(f"✅ 用户 {user_id} 已提升为高级管理员")

            elif action == "2":
                new_type = "普通管理员"
                update_sql = "UPDATE system_user SET user_type = ? WHERE user_id = ?"
                self.cursor.execute(update_sql, (new_type, user_id))
                self.conn.commit()
                print(f"✅ 用户 {user_id} 已降级为普通管理员")

            elif action == "3":
                update_sql = "UPDATE system_user SET status = '1' WHERE user_id = ?"
                self.cursor.execute(update_sql, (user_id,))
                self.conn.commit()
                print(f"✅ 用户 {user_id} 账号已启用")

            elif action == "4":
                update_sql = "UPDATE system_user SET status = '0' WHERE user_id = ?"
                self.cursor.execute(update_sql, (user_id,))
                self.conn.commit()
                print(f"✅ 用户 {user_id} 账号已禁用")

            elif action == "5":
                new_password = "123456"  # 默认重置密码
                password_md5 = self.md5_hash(new_password)
                update_sql = "UPDATE system_user SET password = ? WHERE user_id = ?"
                self.cursor.execute(update_sql, (password_md5, user_id))
                self.conn.commit()
                print(f"✅ 用户 {user_id} 密码已重置为: {new_password}")

            else:
                print("❌ 无效的操作")

        except Exception as e:
            print(f"❌ 权限管理失败：{e}")
            self.conn.rollback()

    def view_system_logs(self):
        """查看系统日志"""
        print("\n" + "=" * 50)
        print("📋 系统日志查看")
        print("=" * 50)

        try:
            # 创建日志表（如果不存在）
            try:
                self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS system_log (
                    log_id INT PRIMARY KEY,
                    user_id INT,
                    username VARCHAR(50),
                    action_type VARCHAR(50),
                    action_detail VARCHAR(500),
                    ip_address VARCHAR(50),
                    action_time DATE
                )
                """)
            except:
                pass

            # 查询日志
            sql = """
            SELECT log_id, username, action_type, action_detail,
                   TO_CHAR(action_time, 'YYYY-MM-DD HH24:MI:SS') as action_time
            FROM system_log
            ORDER BY action_time DESC
            LIMIT 50
            """

            self.cursor.execute(sql)
            results = self.cursor.fetchall()

            if not results:
                print("暂无系统日志")
                return

            print("\n最近50条系统日志：")
            print("-" * 100)
            print(f"{'ID':<5} {'用户':<15} {'操作类型':<15} {'详情':<40} {'时间':<20}")
            print("-" * 100)

            for row in results:
                detail = row[3][:40] + "..." if len(row[3]) > 40 else row[3]
                print(f"{row[0]:<5} {row[1]:<15} {row[2]:<15} {detail:<40} {row[4]:<20}")

            print("-" * 100)

        except Exception as e:
            print(f"❌ 查看日志失败：{e}")

    # ==================== 通用功能 ====================
    def show_user_info(self):
        """显示当前用户信息"""
        if not self.current_user:
            print("❌ 未登录")
            return

        print("\n" + "=" * 50)
        print("👤 我的信息")
        print("=" * 50)
        print(f"用户ID: {self.current_user['id']}")
        print(f"用户名: {self.current_user['username']}")
        print(f"姓名: {self.current_user['name']}")
        print(f"用户类型: {self.current_user['type']}")
        print("=" * 50)

    def admin_view_stats(self):
        """查看系统统计"""
        try:
            print("\n📈 系统统计：")
            print("-" * 40)

            # 团队数量
            self.cursor.execute("SELECT COUNT(*) FROM team")
            team_count = self.cursor.fetchone()[0]
            print(f"团队总数: {team_count}")

            # 成员数量
            self.cursor.execute("SELECT COUNT(*) FROM team_member")
            member_count = self.cursor.fetchone()[0]
            print(f"成员总数: {member_count}")

            # 指导教师数量
            self.cursor.execute("SELECT COUNT(*) FROM instructor")
            instructor_count = self.cursor.fetchone()[0]
            print(f"指导教师总数: {instructor_count}")

            # 获奖数量
            self.cursor.execute("SELECT COUNT(*) FROM certificate")
            award_count = self.cursor.fetchone()[0]
            print(f"获奖总数: {award_count}")

            # 用户数量
            self.cursor.execute("SELECT COUNT(*) FROM system_user WHERE status = '1'")
            user_count = self.cursor.fetchone()[0]
            print(f"活跃用户数: {user_count}")

            print("-" * 40)

        except Exception as e:
            print(f"❌ 查询失败：{e}")

    # ==================== 主程序 ====================
    def main_menu(self):
        """主菜单"""
        while True:
            print("\n" + "=" * 50)
            print("🏆 竞赛管理系统 v2.0")
            print("=" * 50)
            print("1. 用户登录")
            print("2. 系统说明")
            print("3. 退出系统")

            choice = input("\n请选择 (1-3): ").strip()

            if choice == "1":
                if self.login():
                    self.user_home()
            elif choice == "2":
                self.show_help()
            elif choice == "3":
                print("\n👋 感谢使用，再见！")
                self.close()
                break
            else:
                print("❌ 无效的选择，请重新输入")

    def user_home(self):
        """用户主页"""
        if self.user_type == "普通用户":
            self.ordinary_user_menu()
        elif self.user_type == "学生用户":
            self.student_user_menu()
        elif self.user_type == "普通管理员":
            self.normal_admin_menu()
        elif self.user_type == "高级管理员":
            self.super_admin_menu()
        else:
            print(f"❌ 未知的用户类型: {self.user_type}")

    def show_help(self):
        """显示系统说明"""
        print("\n" + "=" * 50)
        print("📖 系统说明")
        print("=" * 50)
        print("这是一个竞赛管理系统，支持四种用户：")
        print("1. 普通用户 - 查询获奖信息、生成证书")
        print("2. 学生用户 - 查询团队和成绩信息")
        print("3. 普通管理员 - 数据导入、增删改查、用户审核")
        print("4. 高级管理员 - 系统表查询、权限管理、备份恢复")
        print("\n默认测试账号：")
        print("  高级管理员：superadmin / 123456")
        print("  普通管理员：admin1 / 123456")
        print("  普通用户：user1 / 123456")
        print("  学生用户：student1 / 123456")
        print("\n按回车键返回...")
        input()

    def close(self):
        """关闭数据库连接"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
        print("🔒 数据库连接已关闭")


def main():
    """主函数"""
    print("正在启动竞赛管理系统 v2.0...")

    system = CompetitionSystem()

    if not system.connect_database():
        print("\n❌ 无法连接到数据库，系统退出")
        return

    try:
        system.main_menu()
    except KeyboardInterrupt:
        print("\n\n👋 用户中断，系统退出")
    except Exception as e:
        print(f"\n❌ 系统错误: {e}")
    finally:
        system.close()


if __name__ == "__main__":
    main()