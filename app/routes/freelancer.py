from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models.user import FreelancerProfile, User
from app.extensions import db

freelancer_bp = Blueprint('freelancer', __name__, url_prefix='/dashboard/freelancer')

def freelancer_required(f):
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'freelancer':
            flash('Access restricted to freelancers only.', 'danger')
            return redirect(url_for('public.index'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

from app.models.contract import Contract, Milestone

@freelancer_bp.route('/')
@login_required
@freelancer_required
def dashboard():
    profile = FreelancerProfile.query.filter_by(user_id=current_user.id).first()
    from app.models.proposal import Proposal
    proposals = Proposal.query.filter_by(freelancer_id=current_user.id).order_by(Proposal.submitted_at.desc()).all()
    contracts = Contract.query.filter_by(freelancer_id=current_user.id).all()
    return render_template('freelancer/dashboard.html', profile=profile, proposals=proposals, contracts=contracts)

@freelancer_bp.route('/milestones/<int:contract_id>')
@login_required
@freelancer_required
def view_milestones(contract_id):
    contract = Contract.query.get_or_404(contract_id)
    if contract.freelancer_id != current_user.id:
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('freelancer.dashboard'))
    
    milestones = Milestone.query.filter_by(contract_id=contract_id).all()
    return render_template('freelancer/milestones.html', contract=contract, milestones=milestones)

@freelancer_bp.route('/milestones/<int:milestone_id>/submit', methods=['POST'])
@login_required
@freelancer_required
def submit_milestone(milestone_id):
    milestone = Milestone.query.get_or_404(milestone_id)
    if milestone.contract.freelancer_id != current_user.id:
        return redirect(url_for('freelancer.dashboard'))
    
    milestone.status = 'submitted'
    db.session.commit()
    
    from app.utils import create_notification
    create_notification(milestone.contract.client_id, f"Work submitted for review: {milestone.title}", "milestone")
    flash('Work submitted for review!', 'success')
    return redirect(url_for('freelancer.view_milestones', contract_id=milestone.contract_id))

@freelancer_bp.route('/earnings')
@login_required
@freelancer_required
def earnings():
    contracts = Contract.query.filter_by(freelancer_id=current_user.id).all()
    contract_ids = [c.id for c in contracts]
    milestones = Milestone.query.filter(Milestone.contract_id.in_(contract_ids)).order_by(Milestone.status.desc()).all()
    
    total_earned = sum(ms.amount for ms in milestones if ms.status == 'approved')
    total_pending = sum(ms.amount for ms in milestones if ms.status == 'submitted')
    
    return render_template('freelancer/earnings.html', 
                           milestones=milestones, 
                           contracts=contracts,
                           total_earned=total_earned,
                           total_pending=total_pending)

@freelancer_bp.route('/profile', methods=['GET', 'POST'])
@login_required
@freelancer_required
def edit_profile():
    profile = FreelancerProfile.query.filter_by(user_id=current_user.id).first()
    
    if request.method == 'POST':
        current_user.bio = request.form.get('bio')
        profile.headline = request.form.get('headline')
        profile.skills = [s.strip() for s in request.form.get('skills', '').split(',') if s.strip()]
        profile.hourly_rate = float(request.form.get('hourly_rate', 0))
        profile.experience_years = int(request.form.get('experience_years', 0))
        profile.availability = request.form.get('availability')

        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('freelancer.dashboard'))

    return render_template('freelancer/profile_edit.html', profile=profile)
