import mysql.connector

# 创建连接
conn = mysql.connector.connect(
  host="localhost",        # 通常是 "localhost"
  user="root",    # 你的MySQL用户名
  password="123456",# 你的MySQL密码
  database="School" # 你要连接的数据库名
)

# 创建一个cursor对象来执行SQL查询
cursor = conn.cursor()

# 执行SQL查询
cursor.execute("SELECT * FROM SC")

# 获取所有记录列表
results = cursor.fetchall()
for row in results:
    print(row)

# 关闭Cursor和Connection
cursor.close()
conn.close()

