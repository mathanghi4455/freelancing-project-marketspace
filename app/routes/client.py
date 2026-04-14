from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models.project import Project
from app.extensions import db
from datetime import datetime

client_bp = Blueprint('client', __name__, url_prefix='/dashboard/client')

def client_required(f):
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'client':
            flash('Access restricted to clients only.', 'danger')
            return redirect(url_for('public.index'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@client_bp.route('/')
@login_required
@client_required
def dashboard():
    projects = Project.query.filter_by(client_id=current_user.id).all()
    return render_template('client/dashboard.html', projects=projects)

@client_bp.route('/post-project', methods=['GET', 'POST'])
@login_required
@client_required
def post_project():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        skills = [s.strip() for s in request.form.get('skills', '').split(',') if s.strip()]
        budget_min = float(request.form.get('budget_min', 0))
        budget_max = float(request.form.get('budget_max', 0))
        deadline_str = request.form.get('deadline')
        deadline = datetime.strptime(deadline_str, '%Y-%m-%d') if deadline_str else None

        new_project = Project(
            client_id=current_user.id,
            title=title,
            description=description,
            required_skills=skills,
            budget_min=budget_min,
            budget_max=budget_max,
            deadline=deadline
        )
        
        db.session.add(new_project)
        db.session.commit()
        
        flash('Project posted successfully!', 'success')
        return redirect(url_for('client.dashboard'))

    return render_template('client/post_project.html')

from app.models.contract import Contract, Milestone

@client_bp.route('/milestones/<int:contract_id>')
@login_required
@client_required
def view_milestones(contract_id):
    contract = Contract.query.get_or_404(contract_id)
    if contract.client_id != current_user.id:
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('client.dashboard'))
    
    milestones = Milestone.query.filter_by(contract_id=contract_id).all()
    return render_template('client/milestones.html', contract=contract, milestones=milestones)

@client_bp.route('/milestones/<int:contract_id>/add', methods=['POST'])
@login_required
@client_required
def add_milestone(contract_id):
    contract = Contract.query.get_or_404(contract_id)
    if contract.client_id != current_user.id:
        return redirect(url_for('client.dashboard'))
    
    title = request.form.get('title')
    description = request.form.get('description')
    amount = float(request.form.get('amount'))
    due_date_str = request.form.get('due_date')
    due_date = datetime.strptime(due_date_str, '%Y-%m-%d') if due_date_str else None
    
    new_ms = Milestone(
        contract_id=contract_id,
        title=title,
        description=description,
        amount=amount,
        due_date=due_date
    )
    db.session.add(new_ms)
    db.session.commit()
    
    from app.utils import create_notification
    create_notification(contract.freelancer_id, f"New milestone created for {contract.project.title}", "milestone")
    flash('Milestone created successfully.', 'success')
    return redirect(url_for('client.view_milestones', contract_id=contract_id))

@client_bp.route('/milestones/<int:milestone_id>/approve', methods=['POST'])
@login_required
@client_required
def approve_milestone(milestone_id):
    milestone = Milestone.query.get_or_404(milestone_id)
    contract = milestone.contract
    
    if contract.client_id != current_user.id:
        return redirect(url_for('client.dashboard'))
    
    milestone.status = 'approved'
    db.session.commit()
    
    from app.utils import create_notification
    create_notification(contract.freelancer_id, f"Milestone '{milestone.title}' approved and paid!", "payment")
    flash('Milestone approved and payment released.', 'success')
    return redirect(url_for('client.view_milestones', contract_id=contract.id))

@client_bp.route('/contract/<int:contract_id>/dispute', methods=['POST'])
@login_required
@client_required
def flag_dispute(contract_id):
    contract = Contract.query.get_or_404(contract_id)
    if contract.client_id != current_user.id:
        return redirect(url_for('client.dashboard'))
    
    contract.status = 'disputed'
    db.session.commit()
    
    from app.utils import create_notification
    create_notification(contract.freelancer_id, f"The contract for {contract.project.title} has been flagged for dispute.", "dispute")
    
    flash('Contract flagged. An administrator will review history.', 'warning')
    return redirect(url_for('client.view_milestones', contract_id=contract_id))

@client_bp.route('/expenses')
@login_required
@client_required
def expenses():
    contracts = Contract.query.filter_by(client_id=current_user.id).all()
    contract_ids = [c.id for c in contracts]
    milestones = Milestone.query.filter(Milestone.contract_id.in_(contract_ids)).order_by(Milestone.status.desc()).all()
    
    total_spent = sum(ms.amount for ms in milestones if ms.status == 'approved')
    total_committed = sum(c.agreed_amount for c in contracts)
    
    return render_template('client/expenses.html', 
                           milestones=milestones, 
                           contracts=contracts,
                           total_spent=total_spent,
                           total_committed=total_committed)
