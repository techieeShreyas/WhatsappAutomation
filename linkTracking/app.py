from flask import Flask, request, redirect
from db import get_db

app=Flask(__name__)

@app.route("/go")
def track_and_redirect():
    utm_content=request.args.get("utm_content")
    print("The utm content is: ", utm_content)
    utm_content_list=[]
    utm_content_list.append(utm_content)

    if utm_content:
        db=get_db()
        cursor=db.cursor()

        cursor.execute("Insert Into utm_logs (contacts) values (%s)", (utm_content_list)
        )
        db.commit()
        cursor.close()
        db.close()
    else:
        print("Error with the utm content extraction.")
    return redirect("https://bachpankart.com/")

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)