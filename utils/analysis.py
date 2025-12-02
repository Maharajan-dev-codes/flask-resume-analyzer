import re
from collections import Counter

# Common resume sections
RESUME_SECTIONS = [
    'education', 'experience', 'skills', 'projects', 
    'certifications', 'awards', 'summary', 'objective'
]

# Common skills for different fields
COMMON_SKILLS = {
    'technical': [
        # ========== INFORMATION TECHNOLOGY ==========
        # Programming Languages
        'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'c', 'ruby', 'php', 
        'swift', 'kotlin', 'go', 'rust', 'scala', 'r', 'matlab', 'perl', 'haskell', 
        'dart', 'elixir', 'julia', 'lua', 'objective-c',
        
        # Web Development
        'html', 'css', 'react', 'angular', 'vue', 'svelte', 'django', 'flask', 'spring', 
        'laravel', 'express', 'ruby on rails', 'asp.net', 'jquery', 'bootstrap', 
        'tailwind css', 'sass', 'less', 'webpack', 'vite', 'next.js', 'nuxt.js',
        'graphql', 'rest api', 'soap',
        
        # Mobile Development
        'react native', 'flutter', 'android development', 'ios development', 
        'mobile app development', 'xamarin', 'ionic', 'cordova',
        
        # Databases
        'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'oracle', 'sqlite', 'mariadb',
        'cassandra', 'dynamodb', 'firebase', 'cosmos db', 'elasticsearch',
        
        # Cloud & DevOps
        'aws', 'azure', 'google cloud', 'docker', 'kubernetes', 'jenkins', 'terraform',
        'ansible', 'ci/cd', 'linux', 'nginx', 'apache', 'git', 'github', 'gitlab',
        
        # Data Science & AI
        'machine learning', 'data analysis', 'data science', 'deep learning', 
        'artificial intelligence', 'natural language processing', 'computer vision',
        'pandas', 'numpy', 'tensorflow', 'pytorch', 'keras', 'scikit-learn', 
        'tableau', 'power bi', 'matplotlib', 'seaborn', 'plotly',
        'big data', 'hadoop', 'spark', 'kafka', 'data mining',

        # ========== BIOLOGY & LIFE SCIENCES ==========
        # Laboratory Techniques
        'pcr', 'gel electrophoresis', 'western blot', 'elisa', 'flow cytometry',
        'cell culture', 'microscopy', 'dna sequencing', 'rna extraction', 'protein purification',
        'chromatography', 'mass spectrometry', 'centrifugation', 'spectrophotometry',
        'immunohistochemistry', 'crispr', 'gene editing', 'cloning',
        
        # Biomedical Fields
        'molecular biology', 'cell biology', 'genetics', 'microbiology', 'biochemistry',
        'immunology', 'neuroscience', 'pharmacology', 'toxicology', 'virology',
        'bioinformatics', 'biotechnology', 'synthetic biology', 'stem cell research',
        
        # Healthcare & Medical
        'clinical research', 'patient care', 'medical coding', 'healthcare management',
        'public health', 'epidemiology', 'clinical trials', 'regulatory affairs',
        'good laboratory practice', 'good manufacturing practice',

        # ========== CHEMISTRY & PHYSICAL SCIENCES ==========
        # Chemistry Techniques
        'organic synthesis', 'analytical chemistry', 'inorganic chemistry', 'physical chemistry',
        'spectroscopy', 'nmr', 'hplc', 'gc-ms', 'lc-ms', 'titration', 'crystallography',
        'polymer chemistry', 'material science', 'nanotechnology', 'electrochemistry',
        
        # Physics & Engineering
        'quantum mechanics', 'thermodynamics', 'optics', 'electromagnetism', 'fluid dynamics',
        'solid state physics', 'nuclear physics', 'astrophysics', 'mechanical engineering',
        'electrical engineering', 'civil engineering', 'chemical engineering',
        
        # Environmental Science
        'environmental monitoring', 'sustainability', 'climate science', 'geology',
        'oceanography', 'meteorology', 'ecology', 'conservation',

        # ========== BUSINESS & COMMERCE ==========
        # Finance & Accounting
        'financial analysis', 'accounting', 'bookkeeping', 'financial modeling', 'budgeting',
        'forecasting', 'auditing', 'taxation', 'quickbooks', 'xero', 'sap fico',
        'investment analysis', 'portfolio management', 'risk management', 'derivatives',
        'corporate finance', 'mergers and acquisitions',
        
        # Marketing & Sales
        'digital marketing', 'social media marketing', 'seo', 'sem', 'content marketing',
        'email marketing', 'market research', 'brand management', 'sales strategy',
        'customer relationship management', 'lead generation', 'business development',
        'e-commerce', 'google analytics', 'google ads',
        
        # Management & Operations
        'project management', 'supply chain management', 'logistics', 'operations management',
        'human resources', 'recruitment', 'training and development', 'performance management',
        'strategic planning', 'business analysis', 'process improvement', 'lean six sigma',
        'quality assurance', 'change management',

        # ========== ARTS & HUMANITIES ==========
        # Creative Arts
        'graphic design', 'ui/ux design', 'illustration', 'photography', 'video editing',
        'motion graphics', '3d modeling', 'animation', 'game design', 'interior design',
        'fashion design', 'industrial design', 'architecture', 'fine arts', 'drawing',
        'painting', 'sculpture', 'printmaking',
        
        # Writing & Communication
        'creative writing', 'technical writing', 'content writing', 'copywriting', 'editing',
        'proofreading', 'journalism', 'public relations', 'social media management',
        'translation', 'linguistics', 'english literature', 'communication studies',
        
        # Performing Arts
        'music production', 'sound design', 'acting', 'dance', 'theater', 'film production',
        'screenwriting', 'directing', 'choreography',

        # ========== SOCIAL SCIENCES ==========
        'psychology', 'sociology', 'anthropology', 'political science', 'economics',
        'international relations', 'public policy', 'urban planning', 'social work',
        'counseling', 'education', 'teaching', 'curriculum development',

        # ========== EDUCATION & RESEARCH ==========
        'academic research', 'scientific writing', 'grant writing', 'literature review',
        'data collection', 'qualitative research', 'quantitative research', 'statistical analysis',
        'teaching', 'curriculum development', 'educational technology', 'student assessment',

        # ========== LEGAL & ADMINISTRATIVE ==========
        'legal research', 'contract law', 'corporate law', 'intellectual property',
        'compliance', 'regulatory compliance', 'paralegal', 'legal writing',
        'administrative support', 'office management', 'executive assistance',
        'event planning', 'facilities management'
    ],
    
    'soft': [
        # ========== UNIVERSAL SOFT SKILLS ==========
        # Communication & Interpersonal
        'communication', 'verbal communication', 'written communication', 'presentation',
        'public speaking', 'active listening', 'negotiation', 'persuasion', 
        'storytelling', 'technical writing', 'customer service', 'interpersonal skills',
        
        # Leadership & Management
        'leadership', 'team leadership', 'project management', 'team management',
        'strategic planning', 'decision making', 'delegation', 'mentoring', 'coaching',
        'conflict resolution', 'change management', 'risk management', 'budget management',
        'resource allocation', 'performance management',
        
        # Teamwork & Collaboration
        'teamwork', 'collaboration', 'cross-functional collaboration', 'relationship building',
        'stakeholder management', 'emotional intelligence', 'diversity and inclusion',
        'team building', 'networking',
        
        # Problem Solving & Analytical
        'problem solving', 'critical thinking', 'analytical thinking', 'research',
        'data analysis', 'troubleshooting', 'root cause analysis', 'strategic thinking',
        'innovation', 'creativity', 'design thinking', 'logical reasoning',
        'quantitative analysis', 'qualitative analysis',
        
        # Personal Effectiveness
        'time management', 'organization', 'planning', 'adaptability', 'flexibility',
        'resilience', 'stress management', 'work ethic', 'reliability', 'initiative',
        'self motivation', 'attention to detail', 'multitasking', 'prioritization',
        'professionalism', 'ethics', 'integrity'
    ]
}
def analyze_resume_content(resume_text, job_description=""):
    """Analyze resume content and provide feedback"""
    results = {
        'skill_gap_analysis': {},
        'resume_score': 0,
        'completeness_score': 0,
        'improvement_suggestions': []
    }
    
    # Convert text to lowercase for easier processing
    text_lower = resume_text.lower()
    
    # Check for resume sections
    section_completeness = check_section_completeness(text_lower)
    completeness_score = calculate_completeness_score(section_completeness)
    results['completeness_score'] = completeness_score
    
    # Extract skills from resume
    resume_skills = extract_skills(text_lower)
    
    # If job description is provided, perform skill gap analysis
    skill_match_percentage = 100  # Default value
    if job_description:
        jd_skills = extract_skills(job_description.lower())
        skill_gap_analysis = perform_skill_gap_analysis(resume_skills, jd_skills)
        results['skill_gap_analysis'] = skill_gap_analysis
        skill_match_percentage = skill_gap_analysis.get('match_percentage', 100)
    
    # Calculate overall resume score
    results['resume_score'] = calculate_resume_score(
        completeness_score, 
        len(resume_skills),
        skill_match_percentage
    )
    
    # Generate improvement suggestions
    results['improvement_suggestions'] = generate_suggestions(
        section_completeness, 
        resume_skills,
        results['skill_gap_analysis'] if job_description else {}
    )
    
    return results

def check_section_completeness(resume_text):
    """Check which resume sections are present"""
    section_presence = {}
    
    for section in RESUME_SECTIONS:
        # Look for section headers (case insensitive)
        pattern = r'\b' + re.escape(section) + r'\b'
        section_presence[section] = bool(re.search(pattern, resume_text, re.IGNORECASE))
    
    return section_presence

def calculate_completeness_score(section_presence):
    """Calculate a completeness score based on presence of key sections"""
    # Weight important sections more heavily
    weights = {
        'education': 20,
        'experience': 25,
        'skills': 20,
        'projects': 15,
        'summary': 10,
        'certifications': 5,
        'awards': 5
    }
    
    score = 0
    for section, present in section_presence.items():
        if present:
            score += weights.get(section, 5)
    
    return min(score, 100)

def extract_skills(text):
    """Extract skills from text"""
    skills_found = []
    
    # Check for technical skills
    for skill in COMMON_SKILLS['technical']:
        if re.search(r'\b' + re.escape(skill) + r'\b', text, re.IGNORECASE):
            skills_found.append(skill)
    
    # Check for soft skills
    for skill in COMMON_SKILLS['soft']:
        if re.search(r'\b' + re.escape(skill) + r'\b', text, re.IGNORECASE):
            skills_found.append(skill)
    
    return skills_found

def perform_skill_gap_analysis(resume_skills, jd_skills):
    """Compare skills between resume and job description"""
    resume_skill_set = set(resume_skills)
    jd_skill_set = set(jd_skills)
    
    # Skills that match
    matching_skills = resume_skill_set.intersection(jd_skill_set)
    
    # Skills missing from resume
    missing_skills = jd_skill_set - resume_skill_set
    
    # Calculate match percentage
    match_percentage = (len(matching_skills) / len(jd_skill_set)) * 100 if jd_skill_set else 100
    
    return {
        'matching_skills': list(matching_skills),
        'missing_skills': list(missing_skills),
        'match_percentage': round(match_percentage, 2)
    }

def calculate_resume_score(completeness_score, skills_count, skill_match_percentage):
    """Calculate overall resume score"""
    # Weights for different factors
    completeness_weight = 0.4
    skills_weight = 0.3
    match_weight = 0.3 if skill_match_percentage < 100 else 0
    
    # Ensure we're working with numbers, not dictionaries or other types
    try:
        completeness_score = float(completeness_score)
        skills_count = float(skills_count)
        skill_match_percentage = float(skill_match_percentage)
    except (ValueError, TypeError):
        # If conversion fails, use default values
        completeness_score = 0
        skills_count = 0
        skill_match_percentage = 0
    
    score = (
        completeness_score * completeness_weight +
        min(skills_count * 2, 100) * skills_weight +  # Cap skills contribution at 100
        skill_match_percentage * match_weight
    )
    
    return round(score)

def generate_suggestions(section_presence, resume_skills, skill_gap_analysis):
    """Generate improvement suggestions"""
    suggestions = []
    
    # Section completeness suggestions
    important_sections = ['education', 'experience', 'skills']
    for section in important_sections:
        if not section_presence.get(section, False):
            suggestions.append(f"Add a '{section.capitalize()}' section to your resume")
    
    # Skills suggestions
    if len(resume_skills) < 5:
        suggestions.append("Consider adding more skills to your resume")
    
    # Skill gap suggestions
    if skill_gap_analysis.get('missing_skills'):
        suggestions.append(f"Consider adding these skills mentioned in the job description: {', '.join(skill_gap_analysis['missing_skills'][:5])}")
    
    # General suggestions
    if not suggestions:
        suggestions.append("Your resume looks good! Consider tailoring it more specifically to each job application.")
    
    return suggestions