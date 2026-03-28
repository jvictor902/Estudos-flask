from flask import Flask

app = Flask(__name__)

from app.views import homepage # tem que ser aqui porque se for no início, pode dar problema de circulamento.