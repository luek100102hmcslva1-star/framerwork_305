from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return "<a href='/acerca'>acercaaaaaa</a>" 
@app.route("/acerca")
def acerca():
    return "<h1>sección acerca</h1>"
 
