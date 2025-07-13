from flask import Flask, render_template, request,make_response,url_for

app = Flask(__name__)

@app.route('/',methods=["GET"])
def page():
    return 'Hello World'

@app.route('/<var>',methods=["GET"])
def pageNew(var):
    return render_template("index.html",var=var)


if __name__ == "__main__":
    app.run(host ="localhost", port = 5050,debug=True)