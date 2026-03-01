from flask import Blueprint, render_template, request, flash, redirect, url_for, current_app
from flask_login import current_user, login_required
from werkzeug.utils import secure_filename
import os
from datetime import datetime
from models.resume import Resume
from extensions import db
from utils.file_processing import allowed_file, process_resume_file
from utils.analysis import analyze_resume_content
from utils.formatting_check import check_formatting_issues
from utils.ats_simulation import check_ats_compatibility

analysis_bp = Blueprint('analysis', __name__)

@analysis_bp.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        # Check if a file was uploaded
        if 'resume' not in request.files:
            flash('No file selected', 'danger')
            return redirect(request.url)
        
        file = request.files['resume']
        job_description = request.form.get('job_description', '')
        
        if file.filename == '':
            flash('No file selected', 'danger')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filepath = None
            try:
                # Secure filename and create upload directory if it doesn't exist
                filename = secure_filename(file.filename)
                upload_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], str(current_user.id))
                os.makedirs(upload_dir, exist_ok=True)
                filepath = os.path.join(upload_dir, filename)
                
                # Save the file
                file.save(filepath)
                
                # Process the resume file
                resume_text = process_resume_file(filepath)
                
                # Create resume record in database
                resume = Resume(
                    user_id=current_user.id,
                    filename=filename,
                    original_filename=file.filename,
                    job_description=job_description
                )
                db.session.add(resume)
                db.session.commit()
                
                # Perform analysis with proper error handling for each component
                analysis_results = analyze_resume_content(resume_text, job_description)
                
                # Formatting analysis with error handling
                try:
                    formatting_results = check_formatting_issues(filepath)
                except Exception as e:
                    formatting_results = {'formatting_score': 0, 'issues': [f'Formatting analysis error: {str(e)}']}
                
                # ATS analysis with error handling
                try:
                    ats_results = check_ats_compatibility(filepath)
                except Exception as e:
                    ats_results = {'ats_score': 0, 'issues': [f'ATS analysis error: {str(e)}']}
                
                # Update resume with analysis results
                resume.skill_gap_analysis = str(analysis_results.get('skill_gap_analysis', {}))
                resume.resume_score = int(analysis_results.get('resume_score', 0))
                resume.completeness_score = int(analysis_results.get('completeness_score', 0))
                resume.formatting_score = int(formatting_results.get('formatting_score', 0))
                resume.ats_score = int(ats_results.get('ats_score', 0))
                resume.improvement_suggestions = str(analysis_results.get('improvement_suggestions', []))
                resume.formatting_issues = str(formatting_results.get('issues', []))
                resume.ats_issues = str(ats_results.get('issues', []))
                
                db.session.commit()
                
                flash('Resume uploaded and analyzed successfully!', 'success')
                return redirect(url_for('analysis.results', resume_id=resume.id))
                
            except Exception as e:
                flash(f'Error processing file: {str(e)}', 'danger')
                # Clean up file if it was saved
                if filepath and os.path.exists(filepath):
                    try:
                        os.remove(filepath)
                    except:
                        pass
                return redirect(request.url)
        else:
            flash('Invalid file type. Please upload PDF or DOCX files only.', 'danger')
            return redirect(request.url)
    
    return render_template('upload.html')

@analysis_bp.route('/results/<int:resume_id>')
@login_required
def results(resume_id):
    resume = Resume.query.get_or_404(resume_id)
    
    # Ensure the user owns this resume
    if resume.user_id != current_user.id:
        flash('You do not have permission to view this resume', 'danger')
        return redirect(url_for('main.dashboard'))
    
    return render_template('results.html', resume=resume)

@analysis_bp.route('/report/<int:resume_id>')
@login_required
def report(resume_id):
    resume = Resume.query.get_or_404(resume_id)
    
    # Ensure the user owns this resume
    if resume.user_id != current_user.id:
        flash('You do not have permission to view this resume', 'danger')
        return redirect(url_for('main.dashboard'))
    
    # Parse the stored data for display
    try:
        skill_gap_analysis = eval(resume.skill_gap_analysis) if resume.skill_gap_analysis else {}
        improvement_suggestions = eval(resume.improvement_suggestions) if resume.improvement_suggestions else []
        formatting_issues = eval(resume.formatting_issues) if resume.formatting_issues else []
        ats_issues = eval(resume.ats_issues) if resume.ats_issues else []
    except Exception as e:
        # If parsing fails, provide empty data and show error
        skill_gap_analysis = {}
        improvement_suggestions = ["Error parsing analysis results"]
        formatting_issues = ["Error parsing formatting issues"]
        ats_issues = ["Error parsing ATS issues"]
        flash('Error loading analysis results', 'warning')
    
    return render_template('report.html', 
                         resume=resume,
                         skill_gap_analysis=skill_gap_analysis,
                         improvement_suggestions=improvement_suggestions,
                         formatting_issues=formatting_issues,
                         ats_issues=ats_issues)