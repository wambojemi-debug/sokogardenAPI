from flask import *
# initialise your flask application
app=Flask(__name__)

@app.route("/api/message")
def message():
    return jsonify({"message":"welcome to modcom"})

@app.route("/api/weather")
def weather():
    return jsonify({"weather":"it's raining"})






app.run(debug=True)


