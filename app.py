from flask import Flask,render_template,request,redirect
import sqlite3
from model import predict_age_group

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("database.db")

@app.route('/')
def home():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM people")
    people = cursor.fetchall()

    conn.close()

    return render_template("index.html",people=people)

@app.route('/add',methods=['GET','POST'])
def add():

    if request.method=="POST":

        name=request.form['name']
        age=request.form['age']
        city=request.form['city']

        conn=connect_db()
        cursor=conn.cursor()

        cursor.execute(
            "INSERT INTO people(name,age,city) VALUES(?,?,?)",
            (name,age,city)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template("add_person.html")

@app.route('/edit/<int:id>',methods=['GET','POST'])
def edit(id):

    conn=connect_db()
    cursor=conn.cursor()

    if request.method=="POST":

        name=request.form['name']
        age=request.form['age']
        city=request.form['city']

        cursor.execute(
            "UPDATE people SET name=?,age=?,city=? WHERE id=?",
            (name,age,city,id)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    cursor.execute("SELECT * FROM people WHERE id=?",(id,))
    person=cursor.fetchone()

    conn.close()

    return render_template(
        "edit_person.html",
        person=person
    )

@app.route('/delete/<int:id>')
def delete(id):

    conn=connect_db()
    cursor=conn.cursor()

    cursor.execute(
        "DELETE FROM people WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/predict/<int:age>')
def predict(age):

    result = predict_age_group(age)

    return {
        "Age":age,
        "Prediction":result
    }

if __name__=="__main__":
    app.run(debug=True)