import pymysql

connection=pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="Tiger",
    database="phone_number"
)

cursor=connection.cursor()
contacts = [8285315856, 6392629462, 7838070318, 9034970240, 9211864298, 8962589175, 9354201765, 9711520093]

query="Insert into BachpankartContacts (phone) values (%s)"

cursor.executemany(query, [(c,) for c in contacts])
connection.commit()

cursor.execute("select * from BachpankartContacts")

rows=cursor.fetchall()

for row in rows:
    print(row)