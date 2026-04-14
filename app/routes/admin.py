from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps
from app.models.user import User
from app.models.project import Project
from app.models.contract import Contract
from app.extensions import db

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('Access denied. Administrator privileges required.', 'danger')
            return redirect(url_for('public.index'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    total_users = User.query.count()
    total_projects = Project.query.count()
    active_contracts = Contract.query.filter_by(status='active').count()
    disputed_contracts = Contract.query.filter_by(status='disputed').count()
    total_volume = db.session.query(db.func.sum(Contract.agreed_amount)).scalar() or 0
    
    recent_users = User.query.order_by(User.id.desc()).limit(5).all()
    recent_projects = Project.query.order_by(Project.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html', 
                           stats={
                               'users': total_users,
                               'projects': total_projects,
                               'contracts': active_contracts,
                               'disputes': disputed_contracts,
                               'volume': total_volume
                           },
                           recent_users=recent_users,
                           recent_projects=recent_projects)

@admin_bp.route('/users')
@login_required
@admin_required
def manage_users():
    users = User.query.all()
    return render_template('admin/users.html', users=users)

@admin_bp.route('/users/<int:user_id>/toggle-status', methods=['POST'])
@login_required
@admin_required
def toggle_user_status(user_id):
    user = User.query.get_or_404(user_id)
    user.is_active = not user.is_active
    db.session.commit()
    flash(f'Status for {user.name} updated.', 'info')
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/disputes')
@login_required
@admin_required
def manage_disputes():
    disputed_contracts = Contract.query.filter_by(status='disputed').all()
    return render_template('admin/disputes.html', contracts=disputed_contracts)

@admin_bp.route('/disputes/<int:contract_id>/resolve', methods=['POST'])
@login_required
@admin_required
def resolve_dispute(contract_id):
    new_status = request.form.get('status') # completed or cancelled
    contract = Contract.query.get_or_404(contract_id)
    contract.status = new_status
    db.session.commit()
    
    flash(f'Contract #{contract.id} has been resolved as {new_status}.', 'success')
    return redirect(url_for('admin.manage_disputes'))
