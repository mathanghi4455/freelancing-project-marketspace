from datetime import datetime
from app.extensions import db

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    required_skills = db.Column(db.JSON) # List of skill strings
    budget_min = db.Column(db.Float)
    budget_max = db.Column(db.Float)
    deadline = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='open') # open, in-progress, closed, completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    client = db.relationship('User', backref='posted_projects', foreign_keys=[client_id])
    proposals = db.relationship('Proposal', backref='project', lazy=True)
    contracts = db.relationship('Contract', backref='project', lazy=True)
