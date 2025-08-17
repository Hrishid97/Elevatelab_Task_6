#!/usr/bin/env python3
"""
Portfolio Website with Flask
A complete personal portfolio website built with Flask, HTML, CSS, and JavaScript.
"""

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-here')

# Configuration
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file upload

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Portfolio data
portfolio_data = {
    "personal_info": {
        "name": "Hrishikesh Apotikar",
        "title": "Full Stack Developer",
        "email": "hrishid97@example.com",
        "phone": "+91 7774942459",
        "location": "Nashik, Maharashtra, India",
        "bio": "Passionate developer with expertise in Python, Flask, and modern web technologies. I love creating elegant solutions to complex problems.",
        "social_links": {
            "github": "https://github.com/hrishid97",
            "linkedin": "https://linkedin.com/in/hrishikesh-apotikar",
            "twitter": "https://twitter.com/hrishid97"
        }
    },
    "skills": [
        {"name": "Python", "level": 90},
        {"name": "Flask", "level": 85},
        {"name": "JavaScript", "level": 80},
        {"name": "HTML/CSS", "level": 85},
        {"name": "SQL", "level": 75},
        {"name": "Docker", "level": 70}
    ],
    "projects": [
        {
            "title": "E-commerce Platform",
            "description": "Full-featured online store with payment integration and admin dashboard",
            "technologies": ["Flask", "SQLAlchemy", "Stripe", "Bootstrap"],
            "github_url": "https://github.com/hrishid97/ecommerce",
            "demo_url": "https://your-ecommerce-demo.herokuapp.com",
            "image": "project1.jpg"
        },
        {
            "title": "Task Management System",
            "description": "Collaborative task management tool with real-time updates",
            "technologies": ["Flask", "Socket.IO", "PostgreSQL", "React"],
            "github_url": "https://github.com/yourusername/taskmanager",
            "demo_url": "https://your-taskmanager-demo.herokuapp.com",
            "image": "project2.jpg"
        },
        {
            "title": "Weather Dashboard",
            "description": "Interactive weather application with location-based forecasts",
            "technologies": ["Flask", "OpenWeather API", "Chart.js", "Bootstrap"],
            "github_url": "https://github.com/yourusername/weatherapp",
            "demo_url": "https://your-weather-demo.herokuapp.com",
            "image": "project3.jpg"
        }
    ],
    "experience": [
        {
            "title": "Senior Full Stack Developer",
            "company": "Tech Solutions Inc.",
            "duration": "2022 - Present",
            "description": "Lead development of web applications using Flask and modern JavaScript frameworks."
        },
        {
            "title": "Python Developer",
            "company": "StartupXYZ",
            "duration": "2020 - 2022",
            "description": "Built RESTful APIs and microservices for a SaaS platform."
        }
    ],
    "education": [
        {
            "degree": "Bachelor of Science in Computer Science",
            "institution": "University of Technology",
            "year": "2020",
            "description": "Graduated with honors, specializing in software engineering"
        }
    ]
}

@app.route('/')
def index():
    """Home page with hero section and introduction."""
    return render_template('index.html', data=portfolio_data)

@app.route('/about')
def about():
    """About page with personal information and skills."""
    return render_template('about.html', data=portfolio_data)

@app.route('/projects')
def projects():
    """Projects page showcasing portfolio projects."""
    return render_template('projects.html', data=portfolio_data)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page with form handling."""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        # Save contact form data
        contact_data = {
            'name': name,
            'email': email,
            'subject': subject,
            'message': message,
            'timestamp': datetime.now().isoformat()
        }
        
        # Save to file (in production, use database)
        with open('contact_submissions.json', 'a') as f:
            json.dump(contact_data, f)
            f.write('\n')
        
        # Send email (configure SMTP settings in production)
        try:
            send_email_notification(contact_data)
            flash('Thank you for your message! I will get back to you soon.', 'success')
        except Exception as e:
            flash('Message sent, but email notification failed. I will still receive your message.', 'warning')
        
        return redirect(url_for('contact'))
    
    return render_template('contact.html', data=portfolio_data)

@app.route('/api/projects')
def api_projects():
    """API endpoint for projects data."""
    return jsonify(portfolio_data['projects'])

@app.route('/api/skills')
def api_skills():
    """API endpoint for skills data."""
    return jsonify(portfolio_data['skills'])

def send_email_notification(contact_data):
    """Send email notification for contact form submissions."""
    # Configure SMTP settings for production
    smtp_server = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.environ.get('SMTP_PORT', '587'))
    smtp_username = os.environ.get('SMTP_USERNAME', 'your-email@gmail.com')
    smtp_password = os.environ.get('SMTP_PASSWORD', 'your-app-password')
    
    msg = MIMEMultipart()
    msg['From'] = smtp_username
    msg['To'] = portfolio_data['personal_info']['email']
    msg['Subject'] = f"Portfolio Contact: {contact_data['subject']}"
    
    body = f"""
    New contact form submission:
    
    Name: {contact_data['name']}
    Email: {contact_data['email']}
    Subject: {contact_data['subject']}
    
    Message:
    {contact_data['message']}
    
    Submitted at: {contact_data['timestamp']}
    """
    
    msg.attach(MIMEText(body, 'plain'))
    
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls()
    server.login(smtp_username, smtp_password)
    server.send_message(msg)
    server.quit()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
