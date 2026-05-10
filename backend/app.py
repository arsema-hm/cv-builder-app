from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import base64
from datetime import datetime
from dotenv import load_dotenv
import re
import requests

load_dotenv()

app = Flask(__name__)
CORS(app)

# ===== FREE HUGGING FACE AI (No Gemini needed) =====
def improve_text_with_huggingface(text, context="professional summary"):
    """Use FREE Hugging Face AI to professionally improve text"""
    if not text or len(text) < 10:
        return text
    
    api_key = os.getenv('HUGGINGFACE_API_KEY', '')
    
    if not api_key:
        return improve_text_basic(text)
    
    try:
        # Using free Mistral model (high quality, completely free)
        API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.3"
        headers = {"Authorization": f"Bearer {api_key}"}
        
        prompt = f"""Improve this {context} for a professional CV. Make it impactful, use action verbs, and sound professional. Keep the same meaning. Return ONLY the improved text, no explanations.

Original: {text}

Improved:"""
        
        response = requests.post(API_URL, headers=headers, json={
            "inputs": prompt,
            "parameters": {"max_length": 500, "temperature": 0.7}
        }, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            if result and isinstance(result, list) and len(result) > 0:
                improved = result[0].get('generated_text', text)
                # Clean up - remove the prompt from response
                improved = improved.replace(prompt, '').strip()
                if improved and len(improved) > 5 and improved != text:
                    return improved[:500]
        else:
            print(f"Hugging Face API error: {response.status_code}")
            
    except Exception as e:
        print(f"Hugging Face error: {e}")
    
    # Fallback to basic improvements
    return improve_text_basic(text)

def improve_text_basic(text):
    """Basic text improvement without API (fallback)"""
    improvements = {
        'responsible for': 'Led and managed',
        'helped': 'Contributed to and supported',
        'did': 'Executed and delivered', 
        'worked on': 'Developed and implemented',
        'good at': 'Proficient and experienced in',
        'learned': 'Mastered and applied',
        'i am': 'Proven track record as',
        'my job': 'Primary responsibilities included',
        'was': 'Served as',
        'made': 'Created and developed',
    }
    
    improved = text
    for old, new in improvements.items():
        if old.lower() in improved.lower():
            improved = re.sub(re.escape(old), new, improved, flags=re.IGNORECASE)
    
    # Capitalize first letter if needed
    if improved and not improved[0].isupper():
        improved = improved[0].upper() + improved[1:]
    
    return improved

# Main AI function (keeps compatibility with existing code)
def improve_text_with_gemini(text, context="professional summary"):
    """Using FREE Hugging Face AI instead of Gemini"""
    return improve_text_with_huggingface(text, context)

# ===== PROFESSIONAL TEMPLATES =====
TEMPLATES = {
    'corporate': {
        'primary': '#1a1a2e',
        'secondary': '#16213e',
        'left_bg': '#0f0f1a',
        'accent': '#e94560',
        'name': '🏢 Corporate Blue'
    },
    'executive': {
        'primary': '#2c3e50',
        'secondary': '#34495e',
        'left_bg': '#1a252f',
        'accent': '#c0392b',
        'name': '👔 Executive Red'
    },
    'modern': {
        'primary': '#374151',
        'secondary': '#4b5563',
        'left_bg': '#1f2937',
        'accent': '#3b82f6',
        'name': '✨ Modern Gray'
    }
}

def generate_html_cv(data):
    """Generate beautiful CV with template support"""
    
    template_name = data.get('template', 'corporate')
    colors = TEMPLATES.get(template_name, TEMPLATES['corporate'])
    
    # Handle profile photo
    profile_photo_html = ''
    if data.get('profile_photo') and data['profile_photo'].startswith('data:image'):
        profile_photo_html = f'''
        <div class="profile-photo">
            <img src="{data['profile_photo']}" alt="Profile Photo">
        </div>
        '''
    
    # Skills HTML
    skills_html = ''
    if data.get('skills') and len(data['skills']) > 0:
        skills_list = data['skills'] if isinstance(data['skills'], list) else [s.strip() for s in data['skills'].split(',')]
        skills_html = f'''
        <div class="left-section">
            <h3>SKILLS</h3>
            <div class="skills-grid">
                {''.join(f'<div class="skill-item">• {skill}</div>' for skill in skills_list if skill)}
            </div>
        </div>
        '''
    
    # Apply AI if checked
    summary_text = data.get('summary', '')
    if data.get('use_ai', False) and summary_text:
        summary_text = improve_text_with_gemini(summary_text, "professional summary")
    
    # Work experience HTML
    work_html = ''
    if data.get('work_experience'):
        work_items = []
        for exp in data['work_experience']:
            if exp.get('title') or exp.get('company'):
                desc = exp.get('description', '')
                if data.get('use_ai', False) and desc:
                    desc = improve_text_with_gemini(desc, "work experience")
                work_items.append(f'''
                <div class="entry">
                    <div class="entry-header">
                        <div class="entry-title">
                            <h4>{exp.get('title', 'Position')}</h4>
                            <div class="company">{exp.get('company', 'Company')}</div>
                        </div>
                        <div class="date">{exp.get('start_date', '')} – {exp.get('end_date', 'Present')}</div>
                    </div>
                    <p>{desc}</p>
                </div>
                ''')
        if work_items:
            work_html = f'''
            <div class="section">
                <h3 class="section-title">WORK EXPERIENCE</h3>
                {''.join(work_items)}
            </div>
            '''
    
    # Education HTML
    education_html = ''
    if data.get('education'):
        edu_items = []
        for edu in data['education']:
            if edu.get('degree') or edu.get('institution'):
                edu_items.append(f'''
                <div class="entry">
                    <div class="entry-header">
                        <div class="entry-title">
                            <h4>{edu.get('degree', 'Degree')}{f' in {edu["field"]}' if edu.get('field') else ''}</h4>
                            <div class="company">{edu.get('institution', 'Institution')}</div>
                        </div>
                        <div class="date">{edu.get('graduation_year', '')}</div>
                    </div>
                    {f'<p>GPA: {edu["gpa"]}</p>' if edu.get('gpa') else ''}
                </div>
                ''')
        if edu_items:
            education_html = f'''
            <div class="section">
                <h3 class="section-title">EDUCATION</h3>
                {''.join(edu_items)}
            </div>
            '''
    
    # Projects HTML
    projects_html = ''
    if data.get('projects'):
        proj_items = []
        for proj in data['projects']:
            if proj.get('name'):
                desc = proj.get('description', '')
                if data.get('use_ai', False) and desc:
                    desc = improve_text_with_gemini(desc, "project description")
                proj_items.append(f'''
                <div class="entry">
                    <h4>{proj.get('name', 'Project')}</h4>
                    <p>{desc}</p>
                    {f'<p><strong>Technologies:</strong> {proj["technologies"]}</p>' if proj.get('technologies') else ''}
                    {f'<p><a href="{proj["link"]}" target="_blank">🔗 View Project</a></p>' if proj.get('link') else ''}
                </div>
                ''')
        if proj_items:
            projects_html = f'''
            <div class="section">
                <h3 class="section-title">PROJECTS</h3>
                {''.join(proj_items)}
            </div>
            '''
    
    # Certifications HTML
    certs_html = ''
    if data.get('certifications'):
        valid_certs = [c for c in data['certifications'] if c]
        if valid_certs:
            certs_html = f'''
            <div class="left-section">
                <h3>CERTIFICATIONS</h3>
                <ul class="cert-list">
                    {''.join(f'<li>📜 {cert}</li>' for cert in valid_certs)}
                </ul>
            </div>
            '''
    
    # Languages HTML
    languages_html = ''
    if data.get('languages'):
        lang_list = [lang.strip() for lang in data['languages'].split(',') if lang.strip()]
        if lang_list:
            languages_html = f'''
            <div class="left-section">
                <h3>LANGUAGES</h3>
                <div class="languages">
                    {''.join(f'<div class="language-item">• {lang}</div>' for lang in lang_list)}
                </div>
            </div>
            '''
    
    # Contact info
    contact_html = '<ul class="contact-info">'
    if data.get('email'): contact_html += f'<li>📧 {data["email"]}</li>'
    if data.get('phone'): contact_html += f'<li>📞 {data["phone"]}</li>'
    if data.get('location'): contact_html += f'<li>📍 {data["location"]}</li>'
    if data.get('linkedin'): contact_html += f'<li>🔗 <a href="{data["linkedin"]}" target="_blank">LinkedIn</a></li>'
    contact_html += '</ul>'
    
    # Complete HTML template
    html_template = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{data.get('full_name', 'CV')} - Professional Resume</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        
        body {{
            font-family: 'Segoe UI', 'Arial', sans-serif;
            background: #e8ecef;
            padding: 40px 20px;
            line-height: 1.5;
        }}
        
        .cv-container {{
            max-width: 1000px;
            margin: 0 auto;
            background: white;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            display: grid;
            grid-template-columns: 300px 1fr;
            min-height: 800px;
        }}
        
        .left-column {{
            background: {colors['left_bg']};
            color: white;
            padding: 30px 25px;
        }}
        
        .profile-photo {{
            text-align: center;
            margin-bottom: 30px;
        }}
        
        .profile-photo img {{
            width: 180px;
            height: 180px;
            border-radius: 50%;
            object-fit: cover;
            border: 4px solid {colors['accent']};
        }}
        
        .left-section {{
            margin-bottom: 30px;
        }}
        
        .left-section h3 {{
            font-size: 16px;
            letter-spacing: 2px;
            margin-bottom: 15px;
            padding-bottom: 8px;
            border-bottom: 2px solid {colors['accent']};
            display: inline-block;
        }}
        
        .contact-info {{
            list-style: none;
            margin-top: 15px;
        }}
        
        .contact-info li {{
            margin-bottom: 12px;
            font-size: 13px;
            display: flex;
            align-items: center;
            gap: 10px;
            word-break: break-word;
        }}
        
        .contact-info a {{
            color: {colors['accent']};
            text-decoration: none;
        }}
        
        .skills-grid {{
            display: flex;
            flex-direction: column;
            gap: 8px;
            margin-top: 10px;
        }}
        
        .skill-item {{
            font-size: 13px;
            padding: 5px 0;
        }}
        
        .right-column {{
            padding: 40px;
            background: white;
        }}
        
        .header {{
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 3px solid {colors['accent']};
        }}
        
        .header h1 {{
            font-size: 32px;
            color: #2c3e50;
            margin-bottom: 8px;
            letter-spacing: 1px;
        }}
        
        .header .title {{
            font-size: 18px;
            color: {colors['accent']};
            font-weight: 500;
        }}
        
        .section {{
            margin-bottom: 30px;
        }}
        
        .section-title {{
            font-size: 18px;
            color: #2c3e50;
            margin-bottom: 15px;
            padding-bottom: 8px;
            border-bottom: 2px solid {colors['accent']};
            letter-spacing: 1px;
        }}
        
        .entry {{
            margin-bottom: 20px;
        }}
        
        .entry-header {{
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
            flex-wrap: wrap;
        }}
        
        .entry-title h4 {{
            font-size: 16px;
            color: #2c3e50;
            margin-bottom: 3px;
        }}
        
        .company {{
            font-size: 14px;
            color: #7f8c8d;
            font-weight: 500;
        }}
        
        .date {{
            font-size: 13px;
            color: #95a5a6;
            font-weight: 500;
        }}
        
        .cert-list {{
            list-style: none;
            padding-left: 0;
            margin-top: 10px;
        }}
        
        .cert-list li {{
            padding: 6px 0;
            padding-left: 25px;
            position: relative;
            font-size: 13px;
        }}
        
        .cert-list li:before {{
            content: "✓";
            position: absolute;
            left: 0;
            color: {colors['accent']};
            font-weight: bold;
        }}
        
        .languages {{
            display: flex;
            flex-direction: column;
            gap: 5px;
            margin-top: 10px;
        }}
        
        .language-item {{
            font-size: 13px;
            padding: 5px 0;
        }}
        
        p {{
            color: #555;
            font-size: 14px;
            line-height: 1.6;
        }}
        
        @media print {{
            body {{ background: white; padding: 0; }}
            .cv-container {{ box-shadow: none; }}
            .left-column {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
        }}
        
        @media (max-width: 768px) {{
            .cv-container {{ grid-template-columns: 1fr; }}
        }}
    </style>
</head>
<body>
    <div class="cv-container">
        <div class="left-column">
            {profile_photo_html}
            <div class="left-section">
                <h3>CONTACT</h3>
                {contact_html}
            </div>
            {skills_html}
            {languages_html}
            {certs_html}
        </div>
        
        <div class="right-column">
            <div class="header">
                <h1>{data.get('full_name', 'Your Name').upper()}</h1>
                <div class="title">{data.get('current_title', 'PROFESSIONAL')}</div>
            </div>
            
            <div class="section">
                <h3 class="section-title">PROFILE</h3>
                <p>{summary_text}</p>
            </div>
            
            {work_html}
            {education_html}
            {projects_html}
        </div>
    </div>
</body>
</html>'''
    
    return html_template

@app.route('/api/generate-cv', methods=['POST'])
def generate_cv():
    try:
        data = request.json
        html_content = generate_html_cv(data)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        name_clean = data.get('full_name', 'resume').replace(' ', '_')
        filename = f"cv_{name_clean}_{timestamp}.html"
        filepath = os.path.join(os.getcwd(), filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return send_file(
            filepath, 
            as_attachment=True, 
            download_name=f"{name_clean}_CV.html",
            mimetype='text/html'
        )
    
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/improve-text', methods=['POST'])
def improve_text():
    try:
        data = request.json
        raw_text = data.get('text', '')
        context = data.get('context', 'description')
        improved = improve_text_with_gemini(raw_text, context)
        return jsonify({'improved_text': improved})
    except Exception as e:
        return jsonify({'improved_text': raw_text})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    print("🚀 Starting CV Builder Backend...")
    print("📁 Using FREE Hugging Face AI (no API key needed for basic mode)")
    print("💡 To enable advanced AI, add HUGGINGFACE_API_KEY to .env")
    app.run(debug=True, port=5000)