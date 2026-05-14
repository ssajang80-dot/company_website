import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, render_template

app = Flask(
    __name__,
    template_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates'),
    static_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static')
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/services')
def services():
    return render_template('index.html')

@app.route('/contact')
def contact():
    return render_template('index.html')