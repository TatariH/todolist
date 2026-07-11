from flask import Flask, request, redirect
import main
app = Flask(__name__)

DONE_PATH = "/done/"

SCRATCH_PATH = "/scratch/"

def task_component(task, id):
    return f"<div>{task}" + f"<button onclick='fetch(\"{DONE_PATH}{id}\")'>Выполнено</button>" + f"<button onclick='fetch(\"{SCRATCH_PATH}{id}\")'>Перечеркнуть</button>" + "</div><br>"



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

@app.route("/scratch")
def scratch_task(id):
    main.handleCommand("scratch", id)


if __name__ == "__main__":
    main.parseDatabase()
    app.run(debug=True)