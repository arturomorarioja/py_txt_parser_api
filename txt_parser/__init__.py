"""
Delimited TXT Parser
"""
__author__ = "Arturo Mora-Rioja"
__date__ = "September 2025"

import os
from dotenv import load_dotenv
from flask import Flask
from flask_cors import CORS
from .txt_parser import bp_txt_parser

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.json.sort_keys = False
    CORS(app)

    app.register_blueprint(bp_txt_parser)

    print(f'### DELIMITED TXT PARSER API ###')
    print(f'Using txt file {app.config.get("DATA_SOURCE")}')

    return app

if __name__ == "__main__":
    create_app().run(host='0.0.0.0', port=os.getenv("PORT"))