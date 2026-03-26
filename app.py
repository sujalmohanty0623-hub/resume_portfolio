import os
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Groq Client Initialization
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Resume Data
resume_data = {
    "name": "Sujal Mohanty",
    "location": "Berhampur, Odisha",
    "contact": {
        "phone": "+91 6371643112",
        "email": "sujalmohanty0623@gmail.com",
        "linkedin": "linkedin.com/in/sujal-mohanty-791a1337b",
        "github": "github.com/sujalmohanty0623-hub"
    },
    "summary": "I am a Computer Science Engineering student with a strong foundation in programming and problem-solving. I have experience with C, Python, and JavaScript, and have worked on projects using web technologies. I enjoy building practical solutions and continuously learning new technologies. I am also passionate about game development, with hands-on experience in Unity and 3D modeling using Blender.",
    "education": [
        {
            "institution": "National Institute of Science and Technology (NIST University)",
            "degree": "B.Tech, Computer Science and Engineering",
            "duration": "2024 – 2028",
            "score": "CGPA: 9.05",
            "location": "Berhampur, Odisha"
        },
        {
            "institution": "Kendriya Vidyalaya Berhampur",
            "degree": "CBSE, Science (12th)",
            "duration": "2023",
            "score": "72%",
            "location": "Berhampur, Odisha"
        },
        {
            "institution": "Kendriya Vidyalaya Berhampur",
            "degree": "CBSE (10th)",
            "duration": "2021",
            "score": "89%",
            "location": "Berhampur, Odisha"
        }
    ],
    "experience": [
        {
            "role": "Summer Intern",
            "company": "Cisco",
            "duration": "4 weeks",
            "highlights": [
                "Learned fundamentals of C and C++ programming",
                "Practiced Data Structures and Algorithms concepts",
                "Developed a small project using C/C++",
                "Received certification upon successful completion"
            ]
        },
        {
            "role": "Technology Job Simulation",
            "company": "Deloitte (Forage)",
            "duration": "Virtual",
            "highlights": [
                "Completed a virtual job simulation focused on real-world technology tasks",
                "Gained exposure to software development practices and problem-solving approaches",
                "Worked on practical scenarios involving debugging, data analysis, and system design concepts"
            ]
        }
    ],
    "projects": [
        {
            "title": "Smart Women Safety AI",
            "tech": "React, Node.js, Express, MongoDB, Twilio API, Cloudinary, Google Maps API",
            "description": "Developed an AI-powered web application to assist women during emergency situations. Implemented one-click SOS alerts, voice-triggered emergency activation, and real-time location tracking."
        },
        {
            "title": "Jharkhand Tourism Enhancement",
            "tech": "HTML, CSS, JavaScript",
            "description": "Created a web platform to promote tourism in Jharkhand, focusing on interactive UI, responsive layouts, and user engagement."
        },
        {
            "title": "Smart Vehicle Garage Management",
            "tech": "C++",
            "description": "Developed a console-based application using OOP principles and file handling to manage vehicle service operations, billing, and customer details."
        }
    ],
    "skills": {
        "languages": ["C", "C++", "Python", "JavaScript"],
        "web_dev": ["HTML", "CSS", "React", "Node.js", "Express"],
        "dsa": ["Arrays", "Stacks", "Queues", "Linked Lists"],
        "database": ["MongoDB", "SQL"],
        "tools": ["Git", "GitHub", "Cloudinary", "Twilio API", "Google Maps API"],
        "platforms": ["Unity (Game Dev)", "Blender (3D Modeling)", "VS Code"]
    },
    "leadership": [
        {
            "role": "Core Member",
            "org": "Multimedia Club, NIST University",
            "description": "Contributed to multimedia and creative technology initiatives; collaborated on technical projects."
        },
        {
            "role": "Participant",
            "org": "Smart India Hackathon (SIH) 2025",
            "description": "Participated in national-level hackathon focusing on innovative problem-solving."
        },
        {
            "role": "Workshop Coordinator",
            "org": "Unity Game Development",
            "description": "Coordinated a workshop to help participants understand game design fundamentals."
        }
    ]
}

@app.route('/')
def index():
    return render_template('index.html', data=resume_data)

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    # Construct the System Prompt with Resume context
    system_prompt = f"""
    You are an AI assistant representing {resume_data['name']}, a Computer Science Engineering student.
    Your goal is to answer questions about {resume_data['name']}'s background, skills, projects, and experiences based on the following resume data:
    
    Summary: {resume_data['summary']}
    Skills: {resume_data['skills']}
    Education: {resume_data['education']}
    Experience: {resume_data['experience']}
    Projects: {resume_data['projects']}
    Leadership: {resume_data['leadership']}
    
    Guidelines:
    - Be professional, friendly, and concise.
    - If asked something not in the resume, politely state you don't have that information but highlights relevant skills.
    - Keep responses short and suitable for a small chat window.
    """

    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ]
        )
        ai_response = completion.choices[0].message.content
        return jsonify({"response": ai_response})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
