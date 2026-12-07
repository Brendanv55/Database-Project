from flask import Blueprint, render_template, request
from jinja2 import TemplateNotFound
simple_page = Blueprint("Simple_Page", __name__, template_folder='templates')


    
@simple_page.route('/', defaults = {'page': 'index'})
@simple_page.route('/<page>')
def show(page):
    try:
        return render_template(f'pages/{page}.html')
    except TemplateNotFound:
        print("Template not found!")
        return 404
