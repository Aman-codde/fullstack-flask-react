from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)

app.secret_key = "simple_secret_key"

@app.route("/")
def index():
    #return "Hello, Flask!"
    return render_template("form.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    email = request.form.get("email")
    
    session["form_data"] = {
        "name": name,
        "email": email
    }
    print(session["form_data"])
    return redirect(url_for("view"))

@app.route("/view")
def view():
    data = session.get("form_data")
    
    if data: 
        return  f'''
        <h2>Form Info</h2>
        <p>Name: {data["name"]}</p>
        <p>Email: {data["email"]}</p>
        '''

    else:
        return "<h2>No data found in session</h2>"
    

if __name__ == "__main__":
    app.run(debug=True)