import pytest
from utils.analysis import extract_skills, check_section_completeness, perform_skill_gap_analysis

def test_extract_skills():
    text = "I have experience with Python, JavaScript, and AWS. Also good at communication and problem solving."
    skills = extract_skills(text)
    
    assert 'python' in skills
    assert 'javascript' in skills
    assert 'aws' in skills
    assert 'communication' in skills
    assert 'problem solving' in skills

def test_check_section_completeness():
    text = """
    EDUCATION
    University of Test, Bachelor of Science
    
    EXPERIENCE
    Software Engineer at Test Company
    
    SKILLS
    Python, JavaScript, AWS
    """
    
    sections = check_section_completeness(text)
    
    assert sections['education'] == True
    assert sections['experience'] == True
    assert sections['skills'] == True
    assert sections['projects'] == False

def test_perform_skill_gap_analysis():
    resume_skills = ['python', 'javascript', 'aws']
    jd_skills = ['python', 'java', 'docker', 'kubernetes']
    
    analysis = perform_skill_gap_analysis(resume_skills, jd_skills)
    
    assert 'python' in analysis['matching_skills']
    assert 'java' in analysis['missing_skills']
    assert 'docker' in analysis['missing_skills']
    assert analysis['match_percentage'] == 25.0  # 1 out of 4 matches