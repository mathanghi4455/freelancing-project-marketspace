from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models.project import Project
from app.models.proposal import Proposal
from app.extensions import db
from app.utils import create_notification

proposals_bp = Blueprint('proposals', __name__)

@proposals_bp.route('/projects/<int:project_id>/apply', methods=['GET', 'POST'])
@login_required
def submit_proposal(project_id):
    if current_user.role != 'freelancer':
        flash('Only freelancers can submit proposals.', 'danger')
        return redirect(url_for('public.project_detail', project_id=project_id))
    
    project = Project.query.get_or_404(project_id)
    
    # Check if user already submitted a proposal
    existing_proposal = Proposal.query.filter_by(project_id=project_id, freelancer_id=current_user.id).first()
    if existing_proposal:
        flash('You have already submitted a proposal for this project.', 'warning')
        return redirect(url_for('public.project_detail', project_id=project_id))

    if request.method == 'POST':
        cover_letter = request.form.get('cover_letter')
        bid_amount = float(request.form.get('bid_amount'))
        estimated_days = int(request.form.get('estimated_days'))

        new_proposal = Proposal(
            project_id=project.id,
            freelancer_id=current_user.id,
            cover_letter=cover_letter,
            bid_amount=bid_amount,
            estimated_days=estimated_days
        )
        
        db.session.add(new_proposal)
        db.session.commit()
        
        create_notification(project.client_id, f"New proposal received for {project.title}", "proposal")
        flash('Proposal submitted successfully!', 'success')
        return redirect(url_for('freelancer.dashboard'))

    return render_template('freelancer/submit_proposal.html', project=project)

from app.models.contract import Contract
from app.models.user import User

@proposals_bp.route('/projects/<int:project_id>/proposals')
@login_required
def view_proposals(project_id):
    project = Project.query.get_or_404(project_id)
    if project.client_id != current_user.id:
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('public.index'))
    
    proposals = Proposal.query.filter_by(project_id=project_id).order_by(Proposal.submitted_at.desc()).all()
    return render_template('client/proposals_list.html', project=project, proposals=proposals)

@proposals_bp.route('/proposals/<int:proposal_id>/accept', methods=['POST'])
@login_required
def accept_proposal(proposal_id):
    proposal = Proposal.query.get_or_404(proposal_id)
    project = proposal.project
    
    if project.client_id != current_user.id:
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('public.index'))

    # Update current proposal
    proposal.status = 'accepted'
    
    # Reject other proposals
    other_proposals = Proposal.query.filter(Proposal.project_id == project.id, Proposal.id != proposal_id).all()
    for p in other_proposals:
        p.status = 'rejected'
    
    # Update project status
    project.status = 'in-progress'
    
    # Create Contract
    new_contract = Contract(
        project_id=project.id,
        freelancer_id=proposal.freelancer_id,
        client_id=current_user.id,
        agreed_amount=proposal.bid_amount
    )
    
    db.session.add(new_contract)
    db.session.commit()
    
    create_notification(proposal.freelancer_id, f"You have been hired for {project.title}!", "hire")
    flash(f'Congrats! You have hired {proposal.freelancer.name}.', 'success')
    return redirect(url_for('client.dashboard'))
