import re
from collections import defaultdict
import os

def check_formatting_issues(filepath):
    """Check for formatting issues in the resume"""
    issues = []
    score = 100  # Start with perfect score
    
    # Check file type and process accordingly
    if filepath.endswith('.docx'):
        issues.extend(check_docx_formatting(filepath))
    elif filepath.endswith('.pdf'):
        issues.extend(check_pdf_formatting(filepath))
    else:
        issues.append("Unsupported file format for detailed formatting analysis")
    
    # Deduct points based on issues found (5 points per issue, max 50 points deduction)
    points_deducted = min(len(issues) * 5, 50)
    score = max(50, 100 - points_deducted)  # Minimum score of 50
    
    return {
        'formatting_score': round(score),
        'issues': issues
    }

def check_docx_formatting(filepath):
    """Check formatting issues in DOCX files"""
    issues = []
    
    try:
        from docx import Document
        doc = Document(filepath)
        
        # Check for consistent font sizes (simplified check)
        font_sizes = set()
        for paragraph in doc.paragraphs:
            if paragraph.style and paragraph.style.font and paragraph.style.font.size:
                font_sizes.add(paragraph.style.font.size.pt)
        
        if len(font_sizes) > 3:
            issues.append("Too many different font sizes detected (inconsistency)")
        
        # Check for proper section headings
        heading_patterns = [r'education', r'experience', r'skills', r'projects', r'summary']
        found_headings = []
        
        for paragraph in doc.paragraphs:
            if paragraph.text and any(re.search(pattern, paragraph.text.lower()) for pattern in heading_patterns):
                found_headings.append(paragraph.text)
        
        if len(found_headings) < 2:
            issues.append("Missing important section headings")
        
        # Check for bullet consistency
        bullet_count = 0
        for paragraph in doc.paragraphs:
            if paragraph.style and 'List' in paragraph.style.name:
                bullet_count += 1
        
        if bullet_count > 0 and bullet_count < 3:
            issues.append("Inconsistent bullet point usage")
            
    except Exception as e:
        issues.append(f"Could not analyze DOCX formatting: {str(e)}")
    
    return issues

def check_pdf_formatting(filepath):
    """Check formatting issues in PDF files"""
    issues = []
    
    try:
        # For PDFs, we'll do a basic text analysis
        with open(filepath, 'rb') as file:
            import PyPDF2
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        
        # Check for section headings
        sections = ['education', 'experience', 'skills', 'projects', 'summary']
        found_sections = []
        
        for section in sections:
            if re.search(rf'\b{section}\b', text.lower()):
                found_sections.append(section)
        
        if len(found_sections) < 2:
            issues.append("Missing important resume sections")
        
        # Check for consistent date formatting
        date_patterns = [
            r'\d{4}[-/]\d{1,2}[-/]\d{1,2}',
            r'\d{1,2}[-/]\d{1,2}[-/]\d{4}',
            r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{4}'
        ]
        
        dates_found = 0
        for pattern in date_patterns:
            if re.search(pattern, text):
                dates_found += 1
        
        if dates_found == 0:
            issues.append("No dates found - consider adding timeline information")
            
    except Exception as e:
        issues.append(f"Could not analyze PDF formatting: {str(e)}")
    
    return issues