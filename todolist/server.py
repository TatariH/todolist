from flask import Flask, request, redirect
import main
app = Flask(__name__)

DONE_PATH = "/done/"

def task_component(task, id):
    return f"<div>{task}<button onclick='fetch(\"{DONE_PATH}{id}\")'>Выполнено</button></div><br>"

@app.route("/")
def home():
    main.parseDatabase()
    with open ("static/index.html", "r", encoding="utf-8") as file:
        html = file.read()
        tasksHtml = ""
        for index in range (len(main.tasks)):
            task = main.tasks[index]
            tasksHtml += task_component(task, index)

        return html.replace("{$tasks}", tasksHtml)
    
@app.route("/done/<id>")
def done(id):
    main.handleCommand("remove", id)

    
@app.route("/add", methods=["post"])
def add_task():
    task = request.form.get("task")
    if task:
        main.handleCommand("add", task)

    return redirect("/")


if __name__ == "__main__":
    main.parseDatabase()
    app.run(debug=True)