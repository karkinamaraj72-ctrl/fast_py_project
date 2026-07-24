from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/home")

def get_home():
    return {"message": "this is test page"}


@app.get("/profile/{user_id}")
def getprofile(user_id:int):

    #Get user profile data from database

    return({
        "id":user_id,
        "name":"Nasmaraj karki",
        "roll_no":"11"
    })


@app.get("/")
def loding_page():
    return HTMLResponse("""
<html>
<body>
<h1>this is my first page</h1><

</body>""")

#### make  one api: get the student data with name

STUDENT_DATA = [
    {"name": "Namaraj", "age": 20, "address": "thm"},
    {"name": "sajan", "age": 22, "address": "tkm"},
    {"name": "ram", "age": 21, "address": "nkt"}  
    {"name": "kushal", "age": 23, "address": "ktm"}


]
@app.get("/student-data}")
def get_student_data(name: str):
    for student in STUDENT_DATA:
        if student["name"].lower() == name:
            return student
    return {"message": "no data found"}



#/student-data?name=Namarj



