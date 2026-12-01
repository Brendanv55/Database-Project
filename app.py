from flask import Flask

from src.scripts import simple_page
from src.scripts import login

app = Flask(__name__)
# 

def main():
    # app.register_blueprint(simple_page)
    app.register_blueprint(login)
    

if __name__ == "__main__":
    app.run(debug=True)