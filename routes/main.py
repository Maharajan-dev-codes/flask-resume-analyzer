from flask import Blueprint, render_template, redirect, url_for
from flask_login import current_user, login_required
from models.resume import Resume

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    resumes = current_user.resumes.order_by(Resume.upload_date.desc()).all()
    return render_template('dashboard.html', resumes=resumes)