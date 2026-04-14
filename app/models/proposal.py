from datetime import datetime
from app.extensions import db

class Proposal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'), nullable=False)
    freelancer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    cover_letter = db.Column(db.Text, nullable=False)
    bid_amount = db.Column(db.Float, nullable=False)
    estimated_days = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), default='pending') # pending, accepted, rejected
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)

    freelancer = db.relationship('User', backref='proposals_submitted', foreign_keys=[freelancer_id])
