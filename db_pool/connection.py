from mysql import connector

connect=connector.connect(
    user="root",
    password="root",
    host="localhost",
    database="management_database"
)
cursor = connect.cursor()
# if connect.is_connected():
#     print("successful")
# else:
#     print("not connected")