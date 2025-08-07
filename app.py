from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET"])
def welcome():
    return "<h1>Welcome to Vinayak Khedwal Channel</h1>"

@app.route("/index", methods=["GET"])
def index():
    return "<h2>Welcome to the index page</h2>"

@app.route('/success/<int:score>')
def success(score):
    return "The person has passed and the score is: " + str(score)

@app.route('/fail/<int:score>')
def fail(score):
    return "The person has failed and the score is: " + str(score)

@app.route("/calculate", methods=["POST", "GET"])
def calculate():
    if request.method == 'GET':
        return render_template('calculate.html')
    else:
        maths = float(request.form['maths'])
        science = float(request.form['science'])
        history = float(request.form['history'])

        average_marks = (maths + science + history) / 3

        # Optional redirect style
        # result = "success" if average_marks >= 50 else "fail"
        # return redirect(url_for(result, score=average_marks))

        return render_template('result.html', results=average_marks)

if __name__ == "__main__":
    app.run(debug=True)
