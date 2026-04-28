# create_sample_resumes.py
from fpdf import FPDF, XPos, YPos
import os

os.makedirs("resumes", exist_ok=True)

candidates = [
    {"name": "Aryan Sharma",       "role": "ML Engineer",           "exp": 5, "edu": "IIT Delhi - B.Tech CS 2018",         "skills": "Python, TensorFlow, PyTorch, Scikit-learn, AWS, Docker",          "summary": "5 years ML experience, deployed 10+ models in production."},
    {"name": "Sarah Johnson",      "role": "Data Scientist",         "exp": 4, "edu": "Stanford - MS Data Science 2019",    "skills": "Python, R, SQL, Pandas, NumPy, Tableau, Machine Learning",         "summary": "Data scientist specializing in NLP and predictive modeling."},
    {"name": "Rahul Verma",        "role": "Backend Developer",      "exp": 6, "edu": "NIT Trichy - B.Tech CS 2017",        "skills": "Java, Spring Boot, Microservices, PostgreSQL, Redis, Kafka",        "summary": "6 years building scalable backend systems for fintech."},
    {"name": "Emily Chen",         "role": "Full Stack Developer",   "exp": 3, "edu": "MIT - B.Sc CS 2020",                 "skills": "React, Node.js, TypeScript, MongoDB, GraphQL, Docker",             "summary": "Full stack dev with strong focus on performance optimization."},
    {"name": "Mohammed Al-Rashid", "role": "DevOps Engineer",        "exp": 7, "edu": "BITS Pilani - B.Tech 2016",          "skills": "AWS, Kubernetes, Terraform, Jenkins, Docker, Linux, CI/CD",        "summary": "DevOps expert managing infra for 50M+ user platforms."},
    {"name": "Priya Patel",        "role": "Data Analyst",           "exp": 2, "edu": "Delhi University - BCA 2021",        "skills": "SQL, Python, Excel, Power BI, Tableau, Statistics",               "summary": "Analyst skilled in turning raw data into business insights."},
    {"name": "James Wilson",       "role": "AI Research Engineer",   "exp": 8, "edu": "Carnegie Mellon - PhD AI 2015",      "skills": "Python, Deep Learning, NLP, Transformers, BERT, GPT, Research",   "summary": "AI researcher with 12 published papers in NLP."},
    {"name": "Sneha Reddy",        "role": "Frontend Developer",     "exp": 3, "edu": "JNTU - B.Tech IT 2020",              "skills": "React, Vue, JavaScript, HTML, CSS, Figma, REST APIs",             "summary": "Frontend developer passionate about accessible UI design."},
    {"name": "Carlos Martinez",    "role": "Cloud Architect",        "exp": 9, "edu": "UCL - M.Sc Cloud Computing 2014",    "skills": "AWS, Azure, GCP, Microservices, Terraform, Python, Java",         "summary": "Designed cloud infra for 3 Fortune 500 companies."},
    {"name": "Ananya Singh",       "role": "NLP Engineer",           "exp": 4, "edu": "IIT Bombay - M.Tech AI 2019",        "skills": "Python, NLTK, SpaCy, BERT, Transformers, HuggingFace, FastAPI",   "summary": "NLP engineer building conversational AI systems."},
    {"name": "David Kim",          "role": "Security Engineer",      "exp": 6, "edu": "Georgia Tech - BS Cybersecurity",    "skills": "Penetration Testing, Python, Linux, Firewalls, SIEM, Splunk",     "summary": "Cybersecurity expert protecting enterprise applications."},
    {"name": "Fatima Malik",       "role": "Data Engineer",          "exp": 5, "edu": "Lahore FAST - BS CS 2018",           "skills": "Python, Spark, Airflow, Hadoop, SQL, AWS S3, Redshift, ETL",      "summary": "Data engineer building pipelines for billion-row datasets."},
    {"name": "Ravi Kumar",         "role": "Mobile Developer",       "exp": 4, "edu": "VIT Vellore - B.Tech 2019",          "skills": "Flutter, Dart, React Native, iOS, Android, Firebase, REST",       "summary": "Mobile dev with 8 published apps on Play Store and App Store."},
    {"name": "Olivia Brown",       "role": "Product Manager",        "exp": 7, "edu": "Harvard - MBA 2016",                 "skills": "Roadmapping, SQL, JIRA, Agile, Scrum, Analytics, Leadership",     "summary": "PM who shipped 20+ features increasing retention by 40%."},
    {"name": "Aditya Nair",        "role": "ML Ops Engineer",        "exp": 5, "edu": "IIIT Hyderabad - M.Tech 2018",       "skills": "Python, MLflow, Kubeflow, Docker, Kubernetes, AWS SageMaker",     "summary": "Specialist in deploying and monitoring ML models at scale."},
    {"name": "Jessica Lee",        "role": "UX Designer",            "exp": 4, "edu": "RISD - BFA Design 2019",             "skills": "Figma, Sketch, User Research, Prototyping, HTML, CSS, Adobe XD",  "summary": "UX designer improving conversion rates through data-driven design."},
    {"name": "Vikram Joshi",       "role": "Blockchain Developer",   "exp": 5, "edu": "IIT Madras - B.Tech 2018",           "skills": "Solidity, Ethereum, Web3.js, Python, Smart Contracts, DeFi",      "summary": "Blockchain dev who built DeFi protocols with $50M TVL."},
    {"name": "Natasha Ivanova",    "role": "Data Scientist",         "exp": 6, "edu": "Moscow State - PhD Statistics 2017", "skills": "Python, R, SQL, Machine Learning, Statistics, TensorFlow",        "summary": "Statistical modeling expert in healthcare and finance domains."},
    {"name": "Karan Mehta",        "role": "Backend Developer",      "exp": 3, "edu": "Pune University - BE CS 2020",       "skills": "Python, Django, Flask, PostgreSQL, Redis, Docker, REST APIs",     "summary": "Python backend developer building microservices architecture."},
    {"name": "Amanda Torres",      "role": "ML Engineer",            "exp": 5, "edu": "Berkeley - MS ML 2018",              "skills": "Python, PyTorch, TensorFlow, Computer Vision, OpenCV, AWS",       "summary": "Computer vision specialist with experience in autonomous vehicles."},
    {"name": "Suresh Babu",        "role": "Database Admin",         "exp": 8, "edu": "Osmania Univ - MCA 2015",            "skills": "Oracle, MySQL, PostgreSQL, MongoDB, SQL, Performance Tuning",     "summary": "DBA managing databases for 10M+ user applications."},
    {"name": "Linda Zhang",        "role": "AI Product Manager",     "exp": 6, "edu": "Tsinghua - MBA + CS 2017",           "skills": "Python, SQL, ML, Product Strategy, JIRA, Data Analysis",         "summary": "Bridges gap between AI research and product delivery."},
    {"name": "Rohan Gupta",        "role": "SDE 2",                  "exp": 4, "edu": "IIT Kanpur - B.Tech CS 2019",        "skills": "Java, C++, DSA, System Design, Microservices, AWS, SQL",         "summary": "Software engineer with strong algorithmic problem solving skills."},
    {"name": "Maria Santos",       "role": "Cybersecurity Analyst",  "exp": 3, "edu": "University of Sao Paulo - BS 2020",  "skills": "Network Security, Python, Linux, Incident Response, CISSP",      "summary": "Analyst specializing in threat detection and incident response."},
    {"name": "Arjun Kapoor",       "role": "GenAI Engineer",         "exp": 3, "edu": "IIT Roorkee - B.Tech 2020",          "skills": "Python, LangChain, OpenAI API, RAG, VectorDB, FastAPI, LLMs",    "summary": "Building RAG pipelines and LLM apps for enterprise clients."},
    {"name": "Sophie Mueller",     "role": "Data Engineer",          "exp": 5, "edu": "TU Munich - MS CS 2018",             "skills": "Python, Spark, Kafka, Airflow, GCP, BigQuery, dbt, SQL",         "summary": "Expert in real-time streaming data pipelines and data warehousing."},
    {"name": "Nikhil Tiwari",      "role": "Site Reliability Eng",   "exp": 6, "edu": "NSIT Delhi - B.Tech 2017",           "skills": "Linux, Python, Go, Prometheus, Grafana, Kubernetes, AWS",        "summary": "SRE maintaining 99.99% uptime for high-traffic applications."},
    {"name": "Isabella Rossi",     "role": "NLP Researcher",         "exp": 7, "edu": "University of Rome - PhD NLP 2016",  "skills": "Python, BERT, GPT, Transformers, PyTorch, Research, HuggingFace","summary": "Published researcher in multilingual NLP and machine translation."},
    {"name": "Harsh Agarwal",      "role": "ML Engineer",            "exp": 2, "edu": "IIIT Delhi - B.Tech 2022",           "skills": "Python, Scikit-learn, TensorFlow, SQL, Pandas, NumPy, Git",      "summary": "Fresh ML engineer eager to solve real-world prediction problems."},
    {"name": "Ana Lima",           "role": "Full Stack Developer",   "exp": 5, "edu": "USP Brazil - BS CS 2018",            "skills": "React, Python, FastAPI, PostgreSQL, Docker, AWS, TypeScript",     "summary": "Full stack developer building SaaS products from 0 to 1."},
]


def create_resume_pdf(candidate: dict, output_path: str):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_margins(20, 20, 20)

    # Name
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 12, candidate["name"],
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Role
    pdf.set_font("Helvetica", "I", 12)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 8, candidate["role"],
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(3)

    # Summary
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Summary",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(0, 6, candidate["summary"])
    pdf.ln(3)

    # Experience
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Experience",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 10)
    exp_text = (
        f"{candidate['role']} - {candidate['exp']} years experience\n"
        f"Worked on production systems, collaborated with cross-functional teams.\n"
        f"Led technical projects and mentored junior engineers."
    )
    pdf.multi_cell(0, 6, exp_text)
    pdf.ln(3)

    # Education
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Education",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, candidate["edu"],
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(3)

    # Technical Skills
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Technical Skills",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(0, 6, candidate["skills"])
    pdf.ln(3)

    # Certifications
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Certifications",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 10)
    cert = f"Certified in {candidate['skills'].split(',')[0].strip()} - 2023"
    pdf.cell(0, 6, cert,
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.output(output_path)
    print(f"  Created: {output_path}")


if __name__ == "__main__":
    print("\n Generating 30 sample resumes...\n")
    for candidate in candidates:
        filename = candidate["name"].lower().replace(" ", "_") + ".pdf"
        path = os.path.join("resumes", filename)
        create_resume_pdf(candidate, path)

    total = len([f for f in os.listdir("resumes") if f.endswith(".pdf")])
    print(f"\n Done! {total} resumes created in resumes/ folder\n")