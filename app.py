from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL
app = Flask(__name__)
# MySQL Config
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'
app.config['MYSQL_DB'] = 'todo_db'
mysql = MySQL(app)
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        task = request.form['task']
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO tasks (title) VALUES (%s)", (task,))
        mysql.connection.commit()
        cur.close()
        return redirect('/')
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM tasks")
    tasks = cur.fetchall()
    cur.close()
    return render_template('index.html', tasks=tasks)

@app.route('/delete/<int:id>')
def delete(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM tasks WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()
    return redirect('/')

@app.route('/done/<int:id>')
def done(id):
    cur = mysql.connection.cursor()
    cur.execute("UPDATE tasks SET status=1 WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()
    return redirect('/')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    cur = mysql.connection.cursor()

    if request.method == 'POST':
        new_title = request.form['task']
        cur.execute("UPDATE tasks SET title=%s WHERE id=%s", (new_title, id))
        mysql.connection.commit()
        cur.close()
        return redirect('/')

    cur.execute("SELECT * FROM tasks WHERE id=%s", (id,))
    task = cur.fetchone()
    cur.close()
    return render_template('edit.html', task=task)

if __name__ == '__main__':
    app.run(debug=True)
