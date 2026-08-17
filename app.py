import os
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

db_path = os.path.join(os.path.dirname(__file__), 'todo.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, default=False)

# 1. READ: Updated to check if a specific row is requested for editing
@app.route("/")
def index():
    todos = Todo.query.all()
    # Read the optional query string payload parameter (e.g., /?edit=3)
    edit_id = request.args.get('edit', type=int)
    return render_template("index.html", todos=todos, edit_id=edit_id)

# 2. CREATE
@app.route("/add", methods=["POST"])
def add_todo():
    task_title = request.form.get("task_title", "").strip()
    if task_title:
        new_todo = Todo(task=task_title, completed=False)
        db.session.add(new_todo)
        db.session.commit()
    return redirect("/")

# 3. UPDATE: Save the textual changes to the row
@app.route("/update/<int:todo_id>", methods=["POST"])
def update_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    updated_title = request.form.get("updated_task", "").strip()
    if updated_title:
        todo.task = updated_title
        db.session.commit()
    return redirect("/")

# 4. TOGGLE
@app.route("/toggle/<int:todo_id>", methods=["POST"])
def toggle_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    todo.completed = not todo.completed
    db.session.commit()
    return redirect("/")

# 5. DELETE
@app.route("/delete/<int:todo_id>", methods=["POST"])
def delete_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    if todo.completed:
        db.session.delete(todo)
        db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5001)
