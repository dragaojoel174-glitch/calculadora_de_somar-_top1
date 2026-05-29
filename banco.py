from flask_sqlalchemy import SQLAlchemy

db= SQLAlchemy()

class Calculo(db.Model):
    id= db.Column(db.Integer, primary_key=True)
    num1= db.Column(db.Float, nullable=False)
    num2= db.Column(db.Float, nullable=False) 
    resultado= db.Column(db.Float, nullable=False)