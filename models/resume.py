from extensions import db
from datetime import datetime

class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)
    job_description = db.Column(db.Text, nullable=True)
    
    # Analysis results
    skill_gap_analysis = db.Column(db.Text, nullable=True)
    resume_score = db.Column(db.Integer, nullable=True)
    completeness_score = db.Column(db.Integer, nullable=True)
    formatting_score = db.Column(db.Integer, nullable=True)
    ats_score = db.Column(db.Integer, nullable=True)
    improvement_suggestions = db.Column(db.Text, nullable=True)
    formatting_issues = db.Column(db.Text, nullable=True)
    ats_issues = db.Column(db.Text, nullable=True)
    
    def __repr__(self):
        return f'<Resume {self.filename}>'