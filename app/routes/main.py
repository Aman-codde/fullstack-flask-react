from flask import Blueprint, render_template, request, session, redirect, url_for, jsonify

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

        if 'form_data' not in session:
            session['form_data'] = []
        session['form_data'].append({'name': name, 'email': email})
        session.modified = True

        return redirect(url_for('main.form_submitted'))

    return render_template('form.html')

@main_bp.route('/form-submitted')
def form_submitted():
    return "Form submitted successfully! <a href='/form'>Submit again</a>"

@main_bp.route('/get-form-data')
def get_form_data():
    data = session.get('form_data', [])
    return jsonify(data)

@main_bp.route('/api/sample', methods=['POST'])
def sample_api():
    data = request.json
    return jsonify({"received": data}), 200