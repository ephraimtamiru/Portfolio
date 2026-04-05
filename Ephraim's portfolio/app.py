from flask import Flask,render_template,request,redirect,url_for,flash

app = Flask(__name__)

app.secret_key = "epha"

student = {
    "name":"Ephraim Tamiru",
    "role":"python Programmer",
    "bio":"I'm a student from HMBS. I started programming 9 months ago and right now I'm really into it. In the future I'm gonna build AI models.",
    "skills":["Python", "HTML/CSS", "Git", "Bootstrap"],
    "github":"https://github.com/ephraimtamiru",
    "email":"ephraimtamiru120@gmail.com",
    "phone":+251919191623,
    "projects":[
        {
            "title":"Smart library Managment system",
            "description":"A console app that organize, accses and store books saving it in json file. ",
            "tech":["Python","OOP","json",],
            "github":"https://github.com/ephraimtamiru/first-shot"
        },
        {
            "title":"Personal Portfolio",
            "description":"A Simple personal Portfolio made using the Python Library flask and some HTML and bootstarp for styling it.",
            "tech":["Python","Flask","HTML/CSS","Bootstrap"],
            "github":"https://github.com/ephraimtamiru"
        }
    ],
    "learning":[
        "Web applications",
        "Flask applications",
        "CRUD applications",
        "APIs and Live data",
        "Data bases",
        "Prompt Engineering"
    ]
}

@app.route("/")
def index():
    return render_template("index.html",student=student)

@app.route("/project")
def project():
    return render_template("project.html",student=student)

@app.route("/contact", methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get("name")
        message = request.form.get("message")
        print(f"name:{name}//message{message}")
        flash("Message successfully sent!", "success")
    
        return redirect(url_for("contact"))
        
    return render_template("contact.html",student=student)



@app.route("/learning")
def learning():
    return render_template("learning.html",student=student)

if __name__ == "__main__":
    app.run()