from flask import Flask , render_template , request, jsonify   

import sqlite3

app = Flask(__name__)
dbname='placementcell.db'

def init_db():
    with sqlite3.connect(dbname) as conn:
        conn.execute(''' create table IF NOT EXISTS studentdetails(
                        sname Text NOT NULL,
                        semail Text NOT NULL,
                        sphone Text NOT NULL,
                        sbranch Text NOT NULL,
                        ssec Text NOT NULL,
                        sAddress Text NOT NULL
                     )''')

init_db()

def createstudentdata():
    data= request.j

@app.route('/home')
def home():
    return "Welcome to MRECW"

@app.route('/Login')
def login():
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)


    # return "<h1>welcome to Login Page In MRECW</h1>"
