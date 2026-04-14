from datetime import datetime
from app.extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), nullable=False) # freelancer, client, admin
    name = db.Column(db.String(100), nullable=False)
    avatar = db.Column(db.String(200), default='default.jpg')
    bio = db.Column(db.Text)
    location = db.Column(db.String(100))
    joined_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_verified = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)

    # Relationships
    freelancer_profile = db.relationship('FreelancerProfile', backref='user', uselist=False)
    client_profile = db.relationship('ClientProfile', backref='user', uselist=False)
    reviews_received = db.relationship('Review', backref='reviewee', foreign_keys='Review.reviewee_id')
    notifications = db.relationship('Notification', backref='user', lazy='dynamic')
    messages_sent = db.relationship('Message', backref='sender', foreign_keys='Message.sender_id')
    messages_received = db.relationship('Message', backref='receiver', foreign_keys='Message.receiver_id')

    @property
    def average_rating(self):
        if not self.reviews_received:
            return 0
        return sum(r.rating for r in self.reviews_received) / len(self.reviews_received)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class FreelancerProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    headline = db.Column(db.String(200))
    skills = db.Column(db.JSON) # List of skills
    hourly_rate = db.Column(db.Float)
    portfolio_links = db.Column(db.JSON)
    experience_years = db.Column(db.Integer)
    availability = db.Column(db.String(50)) # full-time, part-time

class ClientProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    company_name = db.Column(db.String(150))
    company_website = db.Column(db.String(200))
    industry = db.Column(db.String(100))
    company_size = db.Column(db.String(50))
    description = db.Column(db.Text)
