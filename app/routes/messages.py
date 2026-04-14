from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models.review import Message
from app.models.user import User
from app.extensions import db
from sqlalchemy import or_

messages_bp = Blueprint('messages', __name__, url_prefix='/dashboard/messages')

@messages_bp.route('/')
@login_required
def inbox():
    # Get all unique users this person has chatted with
    sent_msgs = Message.query.filter_by(sender_id=current_user.id).all()
    received_msgs = Message.query.filter_by(receiver_id=current_user.id).all()
    
    other_user_ids = set([m.receiver_id for m in sent_msgs] + [m.sender_id for m in received_msgs])
    
    threads = {}
    for uid in other_user_ids:
        other_user = User.query.get(uid)
        last_msg = Message.query.filter(
            or_(
                (Message.sender_id == current_user.id) & (Message.receiver_id == uid),
                (Message.sender_id == uid) & (Message.receiver_id == current_user.id)
            )
        ).order_by(Message.sent_at.desc()).first()
        threads[other_user] = last_msg

    return render_template('messages/inbox.html', threads=threads, active_chat=None)

@messages_bp.route('/<int:user_id>')
@login_required
def chat(user_id):
    active_chat = User.query.get_or_404(user_id)
    
    # Repeat thread aggregation for sidebar
    sent_msgs = Message.query.filter_by(sender_id=current_user.id).all()
    received_msgs = Message.query.filter_by(receiver_id=current_user.id).all()
    other_user_ids = set([m.receiver_id for m in sent_msgs] + [m.sender_id for m in received_msgs])
    if user_id not in other_user_ids: other_user_ids.add(user_id)
    
    threads = {}
    for uid in other_user_ids:
        u = User.query.get(uid)
        l = Message.query.filter(or_((Message.sender_id == current_user.id) & (Message.receiver_id == uid), (Message.sender_id == uid) & (Message.receiver_id == current_user.id))).order_by(Message.sent_at.desc()).first()
        if l: threads[u] = l
        elif u.id == user_id: threads[u] = type('obj', (object,), {'body': 'New conversation'})

    messages = Message.query.filter(
        or_(
            (Message.sender_id == current_user.id) & (Message.receiver_id == user_id),
            (Message.sender_id == user_id) & (Message.receiver_id == current_user.id)
        )
    ).order_by(Message.sent_at.asc()).all()
    
    return render_template('messages/inbox.html', threads=threads, active_chat=active_chat, messages=messages)

@messages_bp.route('/send/<int:receiver_id>', methods=['POST'])
@login_required
def send_message(receiver_id):
    body = request.form.get('body')
    if body:
        new_msg = Message(sender_id=current_user.id, receiver_id=receiver_id, body=body)
        db.session.add(new_msg)
        db.session.commit()
    return redirect(url_for('messages.chat', user_id=receiver_id))
