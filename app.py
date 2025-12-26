from flask import Flask, render_template, send_file
import os

app = Flask(__name__)

@app.route('/favicon.ico')
def favicon():
    favicon_path = os.path.join(os.path.dirname(__file__), 'favicon.ico')
    return send_file(favicon_path, mimetype='image/x-icon')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
