from datetime import datetime
from app.extensions import db

class Contract(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'), nullable=False)
    freelancer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    agreed_amount = db.Column(db.Float, nullable=False)
    start_date = db.Column(db.DateTime, default=datetime.utcnow)
    end_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='active') # active, completed, disputed

    freelancer = db.relationship('User', backref='contracts_as_freelancer', foreign_keys=[freelancer_id])
    client = db.relationship('User', backref='contracts_as_client', foreign_keys=[client_id])
    milestones = db.relationship('Milestone', backref='contract', lazy=True)
    reviews = db.relationship('Review', backref='contract', lazy=True)

class Milestone(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    contract_id = db.Column(db.Integer, db.ForeignKey('contract.id'), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    amount = db.Column(db.Float, nullable=False)
    due_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='pending') # pending, submitted, approved, paid
