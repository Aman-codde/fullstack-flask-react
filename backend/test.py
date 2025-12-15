from flask import Flask, request, session, jsonify

app = Flask(__name__)
app.secret_key = "simple_secret_key"


@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    
    session["form_data"] = {
        "name": name,
        "email": email
    }
    
    return jsonify({"message": "Form data saved successfully"}), 201

@app.route("/view")
def view():
    data = session.get("form_data")
    
    if data: 
        return  jsonify(data), 200

    else:
        return jsonify({ "message": "No data found in session"}), 404
    

if __name__ == "__main__":
    app.run(debug=True)