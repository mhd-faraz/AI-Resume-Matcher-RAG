# create_job_descriptions.py
import os

os.makedirs("job_descriptions", exist_ok=True)

job_descriptions = {

    "ml_engineer.txt": """
Job Title: Senior Machine Learning Engineer
Company: TechCorp AI Labs
Location: Bangalore, India (Hybrid)

About the Role:
We are looking for a Senior Machine Learning Engineer to join our AI team.
You will design, build, and deploy machine learning models at scale.

Responsibilities:
- Build and deploy production-grade ML models using Python and TensorFlow or PyTorch
- Design data pipelines for model training and inference
- Collaborate with data scientists to move models from research to production
- Monitor model performance and implement retraining pipelines
- Work with cloud platforms especially AWS or GCP

Required Qualifications:
- 4+ years of experience in machine learning engineering
- Strong proficiency in Python, TensorFlow, PyTorch, and Scikit-learn
- Experience with MLOps tools such as MLflow, Kubeflow, or SageMaker
- Hands-on experience with Docker and Kubernetes
- Solid understanding of deep learning and NLP concepts

Preferred Qualifications:
- Experience with transformer models and HuggingFace
- Knowledge of distributed training frameworks
- Published research or open source contributions

Compensation: 25-40 LPA
""",

    "data_engineer.txt": """
Job Title: Data Engineer
Company: FinAnalytics Inc
Location: Mumbai, India (Remote)

About the Role:
We are hiring a Data Engineer to build and maintain our data infrastructure.
You will work on large-scale data pipelines that power our analytics platform.

Responsibilities:
- Design and maintain ETL pipelines using Apache Spark and Airflow
- Build data warehouses on AWS Redshift or GCP BigQuery
- Ensure data quality, reliability, and performance at scale
- Work with Kafka for real-time data streaming
- Collaborate with analysts and scientists to provide clean datasets

Required Qualifications:
- 3+ years of experience as a data engineer
- Strong skills in Python and SQL
- Hands-on experience with Spark, Airflow, and Kafka
- Experience with cloud data platforms AWS or GCP
- Knowledge of data modeling and warehouse design

Preferred Qualifications:
- Experience with dbt for data transformation
- Familiarity with Delta Lake or Apache Iceberg
- Knowledge of streaming architectures

Compensation: 20-35 LPA
""",

    "backend_developer.txt": """
Job Title: Senior Backend Developer
Company: Fintech Startup
Location: Hyderabad, India (On-site)

About the Role:
We need a strong backend engineer to build scalable APIs and microservices
for our fintech platform serving 5 million users.

Responsibilities:
- Design and build RESTful APIs and microservices
- Work with PostgreSQL, Redis, and Kafka
- Ensure high availability and low latency of backend services
- Write clean, testable, and well-documented code
- Participate in system design and architecture discussions

Required Qualifications:
- 4+ years of backend development experience
- Proficiency in Python with Django or Flask, or Java with Spring Boot
- Strong knowledge of PostgreSQL, Redis, and message queues
- Experience with Docker and microservices architecture
- Understanding of distributed systems and caching strategies

Preferred Qualifications:
- Experience with Kafka or RabbitMQ
- Knowledge of system design patterns
- Experience in fintech or high-traffic applications

Compensation: 18-30 LPA
""",

    "nlp_engineer.txt": """
Job Title: NLP Engineer
Company: ConversAI Technologies
Location: Pune, India (Hybrid)

About the Role:
We are building next-generation conversational AI products and need
an NLP Engineer to drive our language model development.

Responsibilities:
- Build and fine-tune NLP models using BERT, GPT, and Transformer architectures
- Develop text classification, NER, and question answering systems
- Work with HuggingFace Transformers library extensively
- Build RAG pipelines using vector databases
- Deploy NLP models as APIs using FastAPI

Required Qualifications:
- 3+ years of NLP engineering experience
- Strong Python skills with HuggingFace, SpaCy, and NLTK
- Deep understanding of transformer architectures
- Experience with BERT, GPT, or similar large language models
- Knowledge of vector databases and semantic search

Preferred Qualifications:
- Experience with LangChain and RAG systems
- Published NLP research or Kaggle NLP experience
- Knowledge of multilingual models

Compensation: 20-35 LPA
""",

    "devops_engineer.txt": """
Job Title: Senior DevOps Engineer
Company: CloudScale Solutions
Location: Delhi, India (Remote)

About the Role:
We are looking for a DevOps Engineer to manage our cloud infrastructure
and build CI/CD pipelines for a platform with 50 million users.

Responsibilities:
- Design and manage cloud infrastructure on AWS and Azure
- Build and maintain CI/CD pipelines using Jenkins and GitHub Actions
- Manage container orchestration with Kubernetes
- Write Infrastructure as Code using Terraform
- Monitor systems using Prometheus and Grafana
- Ensure 99.99% uptime SLA for production systems

Required Qualifications:
- 5+ years of DevOps or SRE experience
- Strong expertise in AWS or Azure cloud services
- Hands-on experience with Kubernetes and Docker
- Proficiency in Terraform for infrastructure automation
- Strong Linux administration and scripting skills in Python or Bash

Preferred Qualifications:
- Experience with service mesh technologies like Istio
- Knowledge of security best practices and compliance
- Experience with multi-cloud environments

Compensation: 22-38 LPA
"""
}


if __name__ == "__main__":
    print("\n  Creating job descriptions...\n")

    for filename, content in job_descriptions.items():
        path = os.path.join("job_descriptions", filename)
        with open(path, "w") as f:
            f.write(content.strip())
        print(f"  [OK] Created: {path}")

    total = len(os.listdir("job_descriptions"))
    print(f"\n  Done! {total} job descriptions created in job_descriptions/ folder\n")