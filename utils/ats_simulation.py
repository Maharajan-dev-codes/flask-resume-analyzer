import re
import os

def check_ats_compatibility(filepath):
    """Check how ATS-friendly the resume is"""
    issues = []
    score = 100  # Start with perfect score
    
    # Check file type
    if filepath.endswith('.pdf'):
        # Check if PDF is text-based or image-based
        if is_image_based_pdf(filepath):
            issues.append("PDF appears to be image-based - ATS cannot read text from images")
            score -= 30
    elif filepath.endswith('.docx'):
        # DOCX files are typically ATS-friendly
        issues.extend(check_docx_ats_issues(filepath))
    else:
        issues.append("Unsupported file format for ATS analysis")
        score -= 20
    
    # Check for common ATS issues
    issues.extend(check_common_ats_issues(filepath))
    
    # Deduct points based on issues found
    points_deducted = min(len(issues) * 8, 60)  # Max 60 points deduction
    score = max(40, 100 - points_deducted)  # Minimum score of 40
    
    return {
        'ats_score': round(score),
        'issues': issues
    }

def is_image_based_pdf(filepath):
    """Check if PDF is image-based (not text-based)"""
    try:
        with open(filepath, 'rb') as file:
            import PyPDF2
            pdf_reader = PyPDF2.PdfReader(file)
            
            # Simple check: if first page has very little text, it might be image-based
            if len(pdf_reader.pages) > 0:
                text = pdf_reader.pages[0].extract_text()
                if text and len(text.strip()) < 100:  # Less than 100 characters
                    return True
    except:
        pass
    
    return False

def check_docx_ats_issues(filepath):
    """Check for ATS issues in DOCX files"""
    issues = []
    
    try:
        from docx import Document
        doc = Document(filepath)
        
        # Check for tables
        if len(doc.tables) > 0:
            issues.append("Tables detected - some ATS systems struggle with table content")
        
        # Check for headers/footers
        if len(doc.sections) > 0:
            section = doc.sections[0]
            if (section.header and len(section.header.paragraphs) > 0) or \
               (section.footer and len(section.footer.paragraphs) > 0):
                issues.append("Headers/footers detected - ATS may ignore content in these areas")
                
    except Exception as e:
        issues.append(f"Could not analyze DOCX for ATS compatibility: {str(e)}")
    
    return issues

def check_common_ats_issues(filepath):
    """Check for common ATS issues in any file type"""
    issues = []
    
    try:
        # Extract text for analysis
        text = ""
        if filepath.endswith('.pdf'):
            with open(filepath, 'rb') as file:
                import PyPDF2
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        elif filepath.endswith('.docx'):
            from docx import Document
            doc = Document(filepath)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        
        # Check for important sections
        important_sections = ['experience', 'education', 'skills', 'work history']
        found_sections = []
        
        for section in important_sections:
            if re.search(rf'\b{section}\b', text.lower()):
                found_sections.append(section)
        
        if len(found_sections) < 2:
            issues.append("Missing important resume sections that ATS looks for")
        
        # Check for contact information
        contact_patterns = [
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',  # Email
            r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',  # Phone
            r'\bLinkedIn\.com/\b',  # LinkedIn
        ]
        
        contact_info_found = 0
        for pattern in contact_patterns:
            if re.search(pattern, text):
                contact_info_found += 1
        
        if contact_info_found < 2:
            issues.append("Missing important contact information")
            
    except Exception as e:
        issues.append(f"Could not perform ATS compatibility check: {str(e)}")
    
    return issues