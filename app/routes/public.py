from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models.project import Project
from app.models.user import User, FreelancerProfile
from app.extensions import db

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def index():
    featured_projects = Project.query.order_by(Project.created_at.desc()).limit(3).all()
    return render_template('public/index.html', featured_projects=featured_projects)

@public_bp.route('/projects')
def projects():
    q = request.args.get('q', '')
    budget = request.args.get('budget', '')
    
    query = Project.query.filter_by(status='open')
    
    if q:
        query = query.filter(Project.title.contains(q) | Project.description.contains(q))
    
    if budget == '0-500':
        query = query.filter(Project.budget_max <= 500)
    elif budget == '500-2000':
        query = query.filter(Project.budget_max > 500, Project.budget_max <= 2000)
    elif budget == '2000+':
        query = query.filter(Project.budget_max > 2000)
        
    projects_list = query.order_by(Project.created_at.desc()).all()
    return render_template('public/projects.html', projects=projects_list)

@public_bp.route('/projects/<int:project_id>')
def project_detail(project_id):
    project = Project.query.get_or_404(project_id)
    return render_template('public/project_detail.html', project=project)

@public_bp.route('/freelancers')
def freelancers():
    freelancers_list = User.query.filter_by(role='freelancer').join(FreelancerProfile).all()
    return render_template('public/freelancers.html', freelancers=freelancers_list)

@public_bp.route('/freelancers/<int:user_id>')
def freelancer_detail(user_id):
    freelancer = User.query.filter_by(id=user_id, role='freelancer').first_or_404()
    return render_template('public/freelancer_profile.html', freelancer=freelancer)

@public_bp.route('/about')
def about():
    return render_template('public/about.html')

from app.models.contract import Contract
from app.models.review import Review

@public_bp.route('/contract/<int:contract_id>/review', methods=['GET', 'POST'])
@login_required
def leave_review(contract_id):
    contract = Contract.query.get_or_404(contract_id)
    
    # Identify who is leaving the review and who is receiving it
    if current_user.id == contract.client_id:
        reviewee = User.query.get(contract.freelancer_id)
    elif current_user.id == contract.freelancer_id:
        reviewee = User.query.get(contract.client_id)
    else:
        flash('You are not a part of this contract.', 'danger')
        return redirect(url_for('public.index'))
    
    if request.method == 'POST':
        rating = int(request.form.get('rating'))
        comment = request.form.get('comment')
        
        new_review = Review(
            reviewer_id=current_user.id,
            reviewee_id=reviewee.id,
            contract_id=contract.id,
            rating=rating,
            comment=comment
        )
        db.session.add(new_review)
        db.session.commit()
        
    return render_template('public/leave_review.html', contract=contract, reviewee=reviewee)

from app.models.review import Notification

@public_bp.route('/notifications')
@login_required
def notifications():
    notifs = Notification.query.filter_by(user_id=current_user.id).order_by(Notification.created_at.desc()).all()
    return render_template('public/notifications.html', notifications=notifs)

@public_bp.route('/notifications/mark-read', methods=['POST'])
@login_required
def mark_notifications_read():
    unread = Notification.query.filter_by(user_id=current_user.id, is_read=False).all()
    for n in unread:
        n.is_read = True
    db.session.commit()
    return redirect(url_for('public.notifications'))
