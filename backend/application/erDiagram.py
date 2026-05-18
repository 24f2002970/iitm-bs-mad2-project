# first graphviz install --> pip install graphviz then run this file

from .models import db 
from eralchemy import render_er 

render_er(db.Model.metadata,'diagram.png')