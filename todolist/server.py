from flask import Flask
import main
app = Flask(__name__)

@app.route("/")
def home():
    with open ("static/index.html", "r", encoding="utf-8") as file:
        html = file.read()
        tasksHtml = ""
        for index in range (len(main.tasks)):
            task = main.tasks[index]
            tasksHtml += f"{task}<br>"
        return html.replace("{$tasks}", tasksHtml)
if __name__ == "__main__":
    main.parseDatabase()
    app.run(debug=True)