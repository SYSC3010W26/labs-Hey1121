from flask import Flask, render_template

app = Flask(__name__)


@app.route("/hello")
def hello_sysc3010():
    name = "Esteban" 
    
    # render_template looks inside the /templates folder automatically
    return render_template("hello.html", name_to_display=name)

if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=True)
