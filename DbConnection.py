import pymysql

DB_NAME="Bachpankart"
TABLE_NAME="numbers_9030000000"


connection=pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="Tiger",
    database=DB_NAME
)

cursor=connection.cursor()
start=15
end=5
# lists for Whatsapp status updation 
onWhatsapp=[]
notOnWhatsapp=[]

def printing_lists():
    print("Numbers present on whatsapp: ", onWhatsapp)
    print("Numbers not present on whatsapp: ", notOnWhatsapp)

def updateDB():
    print("Inside the updateDB function.")

    # On Whatsapp
    if onWhatsapp:
        placeholders = ','.join(['%s'] * len(onWhatsapp))
        query=f"UPDATE {TABLE_NAME} SET isOnWhatsapp = 1 WHERE phone IN ({placeholders});"
        cursor.execute(query, onWhatsapp)
        connection.commit()

    # Not On Whatsapp
    if notOnWhatsapp:
        placeholders = ','.join(['%s'] * len(notOnWhatsapp))
        query=f"UPDATE {TABLE_NAME} SET isOnWhatsapp = 0 WHERE phone IN ({placeholders});"
        cursor.execute(query, onWhatsapp)
        connection.commit()
    print("All the updation is completed successfully")

print(f"fetching from {start}")

try:
    # cursor.execute("Select NUMBERS from testdb where status='pending';")
    cursor.execute(f"Select phone from {TABLE_NAME} order by phone asc limit {start}, {end};")
    start+=end

    result=cursor.fetchall()

    numbers = [str(row[0]) for row in result]
    print(f" to {start}")
    print(numbers)
    print(f"Count is: {len(numbers)}")
except:
    print("Error occured")
# finally:
    # cursor.close()
    # connection.close()

exports=numbers
