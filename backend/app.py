from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_mail import Mail, Message
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app, origins=["http://localhost:4200"])

# Mail configuration (optional - configure in .env)
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME', '')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD', '')

mail = Mail(app)

# ==================== DATA ====================

PROFILE = {
    "name": "Mokhtar Saanoun",
    "title": "Ingénieur en Informatique",
    "specialization": "Intelligence Artificielle et Data Science",
    "location": "Tunis, Tunisie",
    "phone": "+216-27 904 735",
    "email": "saanoun.mokhtar@esprit.tn",
    "linkedin": "https://linkedin.com/in/Mokhtar-Saanoun",
    "github": "https://github.com/mokhtarsaanoun9",
    "bio": "Je suis ingénieur diplômé en intelligence artificielle et en data science, passionné par l'IA générative et les solutions innovantes basées sur les données. Créatif, proactif et orienté résultats, je recherche un poste qui me permettra de mettre à profit mes compétences en analyse de données, en modélisation avancée et en technologies intelligentes afin de contribuer à des projets concrets à fort impact."
}

EDUCATION = [
    {
        "institution": "ESPRIT",
        "degree": "Ingénieur en informatique",
        "period": "2020-2025",
        "specialization": "Intelligence Artificielle et Data Science"
    }
]

EXPERIENCE = [
    {
        "title": "Stage de fin d'études",
        "company": "CNSTN",
        "period": "Février – Août 2025",
        "description": "Optimisation du processus d'expertise par l'extraction de données structurées à partir de rapports PDF à l'aide de l'IA générative (RoBERTa), la détection de conteneurs par vision par ordinateur (YOLOv8) et la classification de la contamination via des réseaux de neurones (TabNet).",
        "technologies": ["RoBERTa", "YOLOv8", "TabNet", "RAG", "Streamlit", "Spring Boot", "Angular", "CI/CD"]
    },
    {
        "title": "Stage ingénieur",
        "company": "ESPRIT",
        "period": "Juin – Août 2024",
        "description": "Développement d'une plateforme intelligente de gestion des formations et des données RH. Utilisation de Python, Flask, Angular, Power BI et SSIS pour le web scraping, l'analyse de données et la mise en place d'un système de recommandation intelligent.",
        "technologies": ["Python", "Flask", "Angular", "Power BI", "SSIS"]
    },
    {
        "title": "Freelance – Projets en IA & Data Science",
        "company": "Indépendant",
        "period": "2020 - Présent",
        "description": "Développement de chatbots avec RASA, implémentation de RAG avec LangChain, systèmes de recommandation, web scraping, classification, prédiction de traits de personnalité, extraction de KPI, détection d'émotions, et filtre de CV intelligent.",
        "technologies": ["Python", "RASA", "LangChain", "OpenAI", "Scikit-learn", "Keras", "Flask", "Streamlit"]
    }
]

SKILLS = {
    "programming": [
        {"name": "Python", "level": 95},
        {"name": "JavaScript", "level": 80},
        {"name": "SQL", "level": 85},
        {"name": "R", "level": 70},
        {"name": "C/C++", "level": 65},
        {"name": ".NET", "level": 60}
    ],
    "ai_ml": [
        {"name": "Machine Learning", "level": 90},
        {"name": "Deep Learning", "level": 88},
        {"name": "NLP", "level": 85},
        {"name": "Computer Vision", "level": 80},
        {"name": "IA Générative", "level": 85}
    ],
    "frameworks": [
        {"name": "Flask", "level": 90},
        {"name": "Angular", "level": 85},
        {"name": "Scikit-learn", "level": 92},
        {"name": "Keras/TensorFlow", "level": 85},
        {"name": "LangChain", "level": 80},
        {"name": "RASA", "level": 75}
    ],
    "tools": [
        {"name": "Power BI", "level": 85},
        {"name": "Git", "level": 88},
        {"name": "Docker", "level": 75},
        {"name": "AWS", "level": 70},
        {"name": "Talend", "level": 75}
    ],
    "languages": [
        {"name": "Arabe", "level": "Natif"},
        {"name": "Français", "level": "B2"},
        {"name": "Anglais", "level": "B2"}
    ]
}

PROJECTS = [
    {
        "title": "Détection d'anomalies en vidéosurveillance",
        "description": "Système de détection d'anomalies en temps réel à partir de flux vidéo de parkings, utilisant CNN et Label Encoding.",
        "technologies": ["Python", "CNN", "OpenCV", "Deep Learning"],
        "type": "academic"
    },
    {
        "title": "Plateforme de recrutement intelligente",
        "description": "Plateforme intégrant filtrage CV, web scraping, Power BI et prévision de séries temporelles.",
        "technologies": ["Angular", "Flask", "Power BI", "Talend", "ML"],
        "type": "academic"
    },
    {
        "title": "Chatbot RAG avec LangChain",
        "description": "Implémentation d'un chatbot intelligent basé sur le RAG avec LangChain et OpenAI.",
        "technologies": ["LangChain", "OpenAI", "Python", "RAG"],
        "type": "freelance"
    },
    {
        "title": "Filtre CV Intelligent",
        "description": "Filtre de CV basé sur l'IA générative utilisant RoBERTa et GPT.",
        "technologies": ["RoBERTa", "GPT", "Python", "NLP"],
        "type": "freelance"
    },
    {
        "title": "Extraction KPI avec LangGraph",
        "description": "Système d'extraction automatique de KPI à partir de documents.",
        "technologies": ["LangGraph", "Python", "NLP"],
        "type": "freelance"
    }
]

CERTIFICATIONS = [
    {"name": "Python, Bash and SQL Essentials for Data Engineering", "issuer": "Duke University"},
    {"name": "SQL for Data Science", "issuer": "University of California, Davis"},
    {"name": "Scrum Master Certification", "issuer": "LearnQuest"},
    {"name": "Service-Oriented Architecture", "issuer": "University of Alberta"},
    {"name": "IBM Data Analyst", "issuer": "IBM"},
    {"name": "Meta Database Engineer", "issuer": "Meta"},
    {"name": "Google Advanced Data Analytics", "issuer": "Google"},
    {"name": "Google Data Analytics", "issuer": "Google"},
    {"name": "Linux for Developers", "issuer": "The Linux Foundation"},
    {"name": "Angular for Front End Engineers", "issuer": "Codio"},
    {"name": "Cours de français intermédiaire B1-B2", "issuer": "Institut Polytechnique de Paris"}
]

# ==================== ROUTES ====================

@app.route('/api/profile', methods=['GET'])
def get_profile():
    return jsonify(PROFILE)

@app.route('/api/education', methods=['GET'])
def get_education():
    return jsonify(EDUCATION)

@app.route('/api/experience', methods=['GET'])
def get_experience():
    return jsonify(EXPERIENCE)

@app.route('/api/skills', methods=['GET'])
def get_skills():
    return jsonify(SKILLS)

@app.route('/api/projects', methods=['GET'])
def get_projects():
    return jsonify(PROJECTS)

@app.route('/api/certifications', methods=['GET'])
def get_certifications():
    return jsonify(CERTIFICATIONS)

@app.route('/api/contact', methods=['POST'])
def contact():
    data = request.get_json()
    
    name = data.get('name', '')
    email = data.get('email', '')
    subject = data.get('subject', '')
    message = data.get('message', '')
    
    if not all([name, email, message]):
        return jsonify({"error": "Tous les champs sont requis"}), 400
    
    # Log the contact request (for demo purposes)
    print(f"Contact from: {name} ({email})")
    print(f"Subject: {subject}")
    print(f"Message: {message}")
    
    # If mail is configured, send email
    if app.config['MAIL_USERNAME']:
        try:
            msg = Message(
                subject=f"Portfolio Contact: {subject}",
                sender=app.config['MAIL_USERNAME'],
                recipients=[PROFILE['email']],
                body=f"De: {name} ({email})\n\n{message}"
            )
            mail.send(msg)
        except Exception as e:
            print(f"Email error: {e}")
    
    return jsonify({"success": True, "message": "Message envoyé avec succès!"})

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
