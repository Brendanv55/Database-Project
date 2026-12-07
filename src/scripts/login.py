from flask import Blueprint, render_template, request
login_page = Blueprint("login", __name__, template_folder='templates', url_prefix='/')


@login_page.route('/')
def login():
    return render_template('src/pages/login.html')