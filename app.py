from flask import Flask, render_template, request, flash

app = Flask(__name__) #cria um Flask para o aplicativo
app.secret_key = "123"

@app.route("/hello")
def index():
    flash("Qual é o seu nome?")
    return render_template("index.html")

@app.route("/greet", methods=["POST", "GET"])
def greet():
    flash("Olá, " + (request.form['name_input']) + ", ótimo te conhecer!")
    return render_template("index.html")