from flask import Flask,jsonify
import mysql.connector

app=Flask(__name__)

db=mysql.connector.connect(host="mysql",user="root",password="root",database="appdb")

@app.route("/app")
def hello():
    return jsonify({"message":"hello Mysql and Flask"})
app.run(host="0.0.0.0",port=5000)