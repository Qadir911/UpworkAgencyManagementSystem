from flask import Flask
import os


app = Flask(__name__,
            template_folder="templates",
            static_folder="static")

app.secret_key = os.environ.get("SECRET_KEY",None)

from app.routes import users
from app.routes import skills
from app.routes import userSkills
from app.routes import projects
from app.routes import tasks
from app.routes import jobs
from app.routes import login
from app.routes import dashboard
from app.routes import budgetRules
from app.routes import proposals
from app.routes import powerBi
from app.routes import projectHistory
from app.modules import gemini
from app.modules import email
from app.modules import web_cron
from app.routes import changePassword