'''### info:
    "Arranca" la aplicación.
    "Arranca" el servidor http.

    Dependencias:
      pip install Flask
      pip install mysql-connector-python

    Referencias:
      https://flask.palletsprojects.com/
'''

from flask import Flask
from route import route

app = Flask(__name__, template_folder = "templates", static_folder = "static")

app.config["SECRET_KEY"] = "powerlab_secret_key"

route(app)

if __name__ == "__main__":
    app.run(debug = True)