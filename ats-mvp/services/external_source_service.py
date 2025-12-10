import random

def fetch_mock_external_candidates():
    """
    Returns a list of mock candidates from external sources like LinkedIn, Naukri, Indeed.
    """
    mock_data = [
        {
            "name": "Sarah Connor",
            "email": "sarah.c@linkedin-mock.com",
            "source": "LinkedIn",
            "summary": "Senior AI Researcher with 8 years of experience in Deep Learning and NLP. Previously at OpenAI.",
            "skills": ["Python", "PyTorch", "TensorFlow", "NLP", "LLMs"],
            "experience": "8 years",
            "education": "PhD in CS"
        },
        {
            "name": "Raj Patel",
            "email": "raj.p@naukri-mock.com",
            "source": "Naukri",
            "summary": "Python Backend Developer with 4 years of experience using Django and Flask. Strong SQL knowledge.",
            "skills": ["Python", "Django", "Flask", "PostgreSQL", "Redis"],
            "experience": "4 years",
            "education": "B.Tech in IT"
        },
        {
            "name": "Emily Blunt",
            "email": "emily.b@indeed-mock.com",
            "source": "Indeed",
            "summary": "Data Scientist looking for new opportunities. Skilled in Python, Pandas, and Scikit-Learn.",
            "skills": ["Python", "Pandas", "Scikit-Learn", "Data Analysis"],
            "experience": "2 years",
            "education": "MS in Data Science"
        },
        {
             "name": "Michael Scott",
             "email": "m.scott@linkedin-mock.com",
             "source": "LinkedIn",
             "summary": "Regional Manager with exceptional leadership skills. Learning Python on the weekends.",
             "skills": ["Management", "Sales", "Basic Python"],
             "experience": "15 years",
             "education": "BA"
        }
    ]
    return mock_data
