# CVuE-Resume Analyzer

A Flask-based web application that analyzes resumes for content quality, formatting, and ATS compatibility.

## Features

- User authentication (registration/login)
- Resume upload (PDF and DOCX formats)
- Skill gap analysis against job descriptions
- Resume completeness scoring
- Formatting analysis and suggestions
- ATS compatibility checking
- Detailed reporting and visualization

## Installation

1. Clone the repository:
git clone <repository-url>
cd CVuE-Resume-Analyzer

text

2. Create a virtual environment:
python -m venv venv
source venv/bin/activate # On Windows: venv\Scripts\activate

text

3. Install dependencies:
pip install -r requirements.txt

text

4. Set up environment variables:
export FLASK_APP=app.py
export FLASK_ENV=development
export SECRET_KEY=your-secret-key-here

text

5. Initialize the database:
flask shell

from app import db
db.create_all()
exit()

text

6. Run the application:
flask run

text

7. Open your browser and navigate to `http://localhost:5000`

## Usage

1. Register a new account or login with existing credentials
2. Upload your resume (PDF or DOCX format)
3. Optionally provide a job description for skill gap analysis
4. View the analysis results and detailed report
5. Use the suggestions to improve your resume

## Testing

Run the test suite with:
pytest

text

## File Structure
CVuE-Resume-Analyzer/
├── app.py # Main application file
├── config.py # Configuration settings
├── requirements.txt # Python dependencies
├── models/ # Database models
├── routes/ # Flask routes and views
├── templates/ # HTML templates
├── static/ # CSS, JS, and images
├── utils/ # Utility functions
├── tests/ # Test cases
└── uploads/ # Uploaded resumes (created automatically)

text

## Dependencies

- Flask: Web framework
- Flask-SQLAlchemy: Database ORM
- Flask-Login: User authentication
- PyPDF2: PDF text extraction
- python-docx: DOCX file processing
- pytest: Testing framework

## License

This project is licensed under the MIT License.
Step 11: Install Dependencies and Run the Application
Open Terminal in VS Code:

Click "Terminal" → "New Terminal"

Create Virtual Environment:

bash
python -m venv venv
Activate Virtual Environment:

On Windows:

bash
venv\Scripts\activate
On macOS/Linux:

bash
source venv/bin/activate
Install Dependencies:

bash
pip install -r requirements.txt
Set Environment Variables:

On Windows:

bash
set FLASK_APP=app.py
set FLASK_ENV=development
set SECRET_KEY=your-secret-key-here-change-in-production
On macOS/Linux:

bash
export FLASK_APP=app.py
export FLASK_ENV=development
export SECRET_KEY=your-secret-key-here-change-in-production
Initialize Database:

bash
flask shell
>>> from app import db
>>> db.create_all()
>>> exit()
Run the Application:

bash
flask run
Open Your Browser:

Navigate to http://localhost:5000

Step 12: Test the Application
Register a new account

Login with your credentials

Upload a sample resume (PDF or DOCX)

View the analysis results

Check the detailed report

Additional Tips
VS Code Extensions:

Install "Python" extension for better Python support

Install "HTML CSS Support" for template editing

Install "Bootstrap 5 & Font Awesome Snippets" for easier HTML development

Debugging:

Use VS Code's debugger by setting breakpoints in your code

Check the terminal for any error messages

Database Browser:

Install a SQLite browser to view your database content

Git Integration:

Initialize git repository: git init

Create .gitignore file to exclude sensitive files

Now you have a complete Flask application running in VS Code! The application includes user authentication, resume upload and processing, skill gap analysis, formatting checks, ATS compatibility testing, and comprehensive reporting.


