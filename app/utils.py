from app.models.review import Notification
from app.extensions import db

def create_notification(user_id, message, n_type):
    new_notif = Notification(
        user_id=user_id,
        message=message,
        type=n_type
    )
    db.session.add(new_notif)
    db.session.commit()
