let skills = [];
let currentStep = 1;
const totalSteps = 6;
let selectedTemplate = 'modern';
let profilePhotoBase64 = '';

// Template selection
document.querySelectorAll('.template-option').forEach(option => {
    option.addEventListener('click', () => {
        document.querySelectorAll('.template-option').forEach(opt => opt.classList.remove('selected'));
        option.classList.add('selected');
        selectedTemplate = option.getAttribute('data-template');
        updatePreview();
    });
});

// Profile photo handling
const photoInput = document.getElementById('profile_photo');
if (photoInput) {
    photoInput.addEventListener('change', function(e) {
        const file = e.target.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = function(event) {
                profilePhotoBase64 = event.target.result;
                const preview = document.getElementById('photo_preview');
                if (preview) {
                    preview.innerHTML = `<img src="${profilePhotoBase64}" style="width: 100px; height: 100px; border-radius: 50%; object-fit: cover; border: 3px solid #667eea;">`;
                }
            };
            reader.readAsDataURL(file);
        }
    });
}

// Skills management
const addSkillBtn = document.getElementById('add-skill-btn');
if (addSkillBtn) {
    addSkillBtn.addEventListener('click', () => {
        const skillInput = document.getElementById('skill-input');
        const skill = skillInput.value.trim();
        if (skill && !skills.includes(skill)) {
            skills.push(skill);
            renderSkills();
            skillInput.value = '';
        }
    });
}

function renderSkills() {
    const container = document.getElementById('skills-container');
    if (container) {
        container.innerHTML = skills.map(skill => `
            <div class="skill-badge">
                ${skill} <i class="fas fa-times" onclick="removeSkill('${skill}')"></i>
            </div>
        `).join('');
    }
}

function removeSkill(skill) {
    skills = skills.filter(s => s !== skill);
    renderSkills();
}

// Navigation
document.querySelectorAll('.next-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        if (validateStep(currentStep)) {
            document.getElementById(`step${currentStep}`).classList.remove('active');
            currentStep++;
            document.getElementById(`step${currentStep}`).classList.add('active');
            updateProgressBar();
            if (currentStep === totalSteps) {
                updatePreview();
            }
        }
    });
});

document.querySelectorAll('.prev-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.getElementById(`step${currentStep}`).classList.remove('active');
        currentStep--;
        document.getElementById(`step${currentStep}`).classList.add('active');
        updateProgressBar();
    });
});

function updateProgressBar() {
    document.querySelectorAll('.progress-step').forEach((step, index) => {
        if (index + 1 === currentStep) {
            step.classList.add('active');
        } else {
            step.classList.remove('active');
        }
        if (index + 1 < currentStep) {
            step.classList.add('completed');
        } else {
            step.classList.remove('completed');
        }
    });
}

function validateStep(step) {
    if (step === 1) {
        const name = document.getElementById('full_name').value;
        const email = document.getElementById('email').value;
        const phone = document.getElementById('phone').value;
        if (!name || !email || !phone) {
            alert('Please fill in Name, Email, and Phone');
            return false;
        }
        if (!email.includes('@')) {
            alert('Please enter a valid email');
            return false;
        }
    }
    if (step === 2) {
        const summary = document.getElementById('summary').value;
        if (!summary) {
            alert('Please enter a professional summary');
            return false;
        }
    }
    return true;
}

// Dynamic sections
const addExperienceBtn = document.getElementById('add-experience');
if (addExperienceBtn) {
    addExperienceBtn.addEventListener('click', () => {
        const container = document.getElementById('work-experience-container');
        const index = container.children.length + 1;
        const newExp = document.createElement('div');
        newExp.className = 'card';
        newExp.innerHTML = `
            <h4>📌 Experience #${index}</h4>
            <button type="button" class="remove-btn" style="background:#dc3545; color:white; padding:5px 12px; border:none; border-radius:20px; cursor:pointer;">Remove</button>
            <div class="form-row">
                <div class="form-group"><label>Job Title</label><input type="text" class="exp-title" placeholder="Your position"></div>
                <div class="form-group"><label>Company</label><input type="text" class="exp-company" placeholder="Company name"></div>
            </div>
            <div class="form-row">
                <div class="form-group"><label>Start Date</label><input type="text" class="exp-start" placeholder="Jan 2020"></div>
                <div class="form-group"><label>End Date</label><input type="text" class="exp-end" placeholder="Present"></div>
            </div>
            <div class="form-group"><label>Description</label><textarea class="exp-desc" rows="3" placeholder="Describe your achievements..."></textarea></div>
        `;
        container.appendChild(newExp);
        newExp.querySelector('.remove-btn').addEventListener('click', () => newExp.remove());
    });
}

const addEducationBtn = document.getElementById('add-education');
if (addEducationBtn) {
    addEducationBtn.addEventListener('click', () => {
        const container = document.getElementById('education-container');
        const index = container.children.length + 1;
        const newEdu = document.createElement('div');
        newEdu.className = 'card';
        newEdu.innerHTML = `
            <h4>🎓 Education #${index}</h4>
            <button type="button" class="remove-btn" style="background:#dc3545; color:white; padding:5px 12px; border:none; border-radius:20px; cursor:pointer;">Remove</button>
            <div class="form-row">
                <div class="form-group"><label>Degree</label><input type="text" class="edu-degree" placeholder="Bachelor of Science"></div>
                <div class="form-group"><label>Field</label><input type="text" class="edu-field" placeholder="Computer Science"></div>
            </div>
            <div class="form-group"><label>Institution</label><input type="text" class="edu-institution" placeholder="University Name"></div>
            <div class="form-row">
                <div class="form-group"><label>Year</label><input type="text" class="edu-year" placeholder="2020"></div>
                <div class="form-group"><label>GPA</label><input type="text" class="edu-gpa" placeholder="3.8/4.0"></div>
            </div>
        `;
        container.appendChild(newEdu);
        newEdu.querySelector('.remove-btn').addEventListener('click', () => newEdu.remove());
    });
}

const addProjectBtn = document.getElementById('add-project');
if (addProjectBtn) {
    addProjectBtn.addEventListener('click', () => {
        const container = document.getElementById('projects-container');
        const index = container.children.length + 1;
        const newProject = document.createElement('div');
        newProject.className = 'card';
        newProject.innerHTML = `
            <h4>Project #${index}</h4>
            <button type="button" class="remove-btn" style="background:#dc3545; color:white; padding:5px 12px; border:none; border-radius:20px; cursor:pointer;">Remove</button>
            <div class="form-group"><label>Project Name</label><input type="text" class="project-name" placeholder="Project name"></div>
            <div class="form-group"><label>Description</label><textarea class="project-desc" rows="2"></textarea></div>
            <div class="form-group"><label>Technologies</label><input type="text" class="project-tech" placeholder="Tools used"></div>
            <div class="form-group"><label>Link</label><input type="url" class="project-link" placeholder="https://..."></div>
        `;
        container.appendChild(newProject);
        newProject.querySelector('.remove-btn').addEventListener('click', () => newProject.remove());
    });
}

const addCertificationBtn = document.getElementById('add-certification');
if (addCertificationBtn) {
    addCertificationBtn.addEventListener('click', () => {
        const container = document.getElementById('certifications-container');
        const index = container.children.length + 1;
        const newCert = document.createElement('div');
        newCert.className = 'card';
        newCert.innerHTML = `
            <h4>Certification #${index}</h4>
            <button type="button" class="remove-btn" style="background:#dc3545; color:white; padding:5px 12px; border:none; border-radius:20px; cursor:pointer;">Remove</button>
            <input type="text" class="cert-name" style="width:100%;" placeholder="Certification name">
        `;
        container.appendChild(newCert);
        newCert.querySelector('.remove-btn').addEventListener('click', () => newCert.remove());
    });
}

function updatePreview() {
    const preview = document.getElementById('preview-content');
    if (!preview) return;
    
    const name = document.getElementById('full_name').value || 'Your Name';
    const email = document.getElementById('email').value;
    const phone = document.getElementById('phone').value;
    const summary = document.getElementById('summary').value || 'Not provided';
    const currentTitle = document.getElementById('current_title').value || '';
    
    preview.innerHTML = `
        <div style="font-family: 'Inter', sans-serif;">
            <h2 style="color: #2c3e50; margin-bottom: 5px;">${name}</h2>
            ${currentTitle ? `<p style="color: #667eea; font-weight: 600; margin-bottom: 10px;">${currentTitle}</p>` : ''}
            <p style="color: #6c757d;">${email} | ${phone}</p>
            <hr style="margin: 15px 0;">
            <h3 style="color: #667eea; margin-bottom: 10px;">Professional Summary</h3>
            <p>${summary}</p>
            <h3 style="color: #667eea; margin: 20px 0 10px;">Skills</h3>
            <div style="display: flex; flex-wrap: wrap; gap: 8px;">
                ${skills.length > 0 ? skills.map(s => `<span style="background:#667eea; color:white; padding:5px 12px; border-radius:20px; font-size:12px;">${s}</span>`).join('') : '<p>No skills added yet</p>'}
            </div>
            <p style="margin-top: 20px; color: #28a745; text-align: center;">✅ Ready to generate your professional CV!</p>
        </div>
    `;
}

// Form submission
const cvForm = document.getElementById('cv-form');
if (cvForm) {
    cvForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        console.log("Generating CV...");
        
        // Collect work experience
        const workExperience = [];
        document.querySelectorAll('#work-experience-container .card').forEach((exp) => {
            const title = exp.querySelector('.exp-title')?.value || '';
            const company = exp.querySelector('.exp-company')?.value || '';
            if (title || company) {
                workExperience.push({
                    title: title,
                    company: company,
                    start_date: exp.querySelector('.exp-start')?.value || '',
                    end_date: exp.querySelector('.exp-end')?.value || 'Present',
                    description: exp.querySelector('.exp-desc')?.value || ''
                });
            }
        });
        
        // Collect education
        const education = [];
        document.querySelectorAll('#education-container .card').forEach((edu) => {
            const degree = edu.querySelector('.edu-degree')?.value || '';
            const institution = edu.querySelector('.edu-institution')?.value || '';
            if (degree || institution) {
                education.push({
                    degree: degree,
                    field: edu.querySelector('.edu-field')?.value || '',
                    institution: institution,
                    graduation_year: edu.querySelector('.edu-year')?.value || '',
                    gpa: edu.querySelector('.edu-gpa')?.value || ''
                });
            }
        });
        
        // Collect projects
        const projects = [];
        document.querySelectorAll('#projects-container .card').forEach((proj) => {
            const name = proj.querySelector('.project-name')?.value || '';
            if (name) {
                projects.push({
                    name: name,
                    description: proj.querySelector('.project-desc')?.value || '',
                    technologies: proj.querySelector('.project-tech')?.value || '',
                    link: proj.querySelector('.project-link')?.value || ''
                });
            }
        });
        
        // Collect certifications
        const certifications = [];
        document.querySelectorAll('#certifications-container .card').forEach(cert => {
            const name = cert.querySelector('.cert-name')?.value;
            if (name && name.trim()) {
                certifications.push(name.trim());
            }
        });
        
        const formData = {
            user_id: Date.now().toString(),
            full_name: document.getElementById('full_name')?.value || '',
            email: document.getElementById('email')?.value || '',
            phone: document.getElementById('phone')?.value || '',
            location: document.getElementById('location')?.value || '',
            linkedin: document.getElementById('linkedin')?.value || '',
            portfolio: document.getElementById('portfolio')?.value || '',
            current_title: document.getElementById('current_title')?.value || '',
            industry: document.getElementById('industry')?.value || '',
            summary: document.getElementById('summary')?.value || '',
            skills: skills,
            languages: document.getElementById('languages')?.value || '',
            work_experience: workExperience,
            education: education,
            projects: projects,
            certifications: certifications,
            profile_photo: profilePhotoBase64,
            template: selectedTemplate,
            use_ai: document.getElementById('use-ai')?.checked || false
        };
        
        console.log("Form Data:", formData);
        
        const generateBtn = document.getElementById('generate-btn');
        const originalText = generateBtn.textContent;
        generateBtn.textContent = '⏳ Generating your CV...';
        generateBtn.disabled = true;
        
        try {
            const response = await fetch('http://localhost:5000/api/generate-cv', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            });
            
            console.log("Response status:", response.status);
            
            if (response.ok) {
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                const fileName = `${formData.full_name.replace(/\s/g, '_')}_CV.html`;
                a.download = fileName;
                document.body.appendChild(a);
                a.click();
                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);
                alert('✅ Your professional CV has been generated! Open the file and press Ctrl+P to save as PDF.');
            } else {
                const error = await response.json();
                alert('Error: ' + (error.error || 'Something went wrong'));
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Connection error. Make sure backend is running on http://localhost:5000');
        } finally {
            generateBtn.textContent = originalText;
            generateBtn.disabled = false;
        }
    });
}

console.log("CV Builder Ready!");