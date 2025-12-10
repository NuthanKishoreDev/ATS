import os

RESUMES_DIR = "data/resumes"
os.makedirs(RESUMES_DIR, exist_ok=True)

resume_1 = """
Name: Alice Johnson
Email: alice.j@example.com
Summary: Senior Backend Engineer with 7 years of experience in Python, FastAPI, and Microservices.
Skills: Python, Django, FastAPI, Docker, Kubernetes, PostgreSQL, AWS.
Experience:
- Senior Backend Developer at TechCorp (2020-Present): Led a team of 5, built scalable APIs using FastAPI.
- Backend Developer at StartUp Inc (2017-2020): Developed REST APIs using Django DRF.
Education: BS in Computer Science, MIT.
"""

resume_2 = """
Name: Bob Smith
Email: bob.smith@example.com
Summary: Frontend Developer focusing on React and Next.js.
Skills: JavaScript, TypeScript, React, Next.js, HTML, CSS, TailwindCSS.
Experience:
- Frontend Engineer at WebSolutions (2021-Present): Built responsive dashboards.
- Junior Dev at Agency X (2019-2021): Maintenance of legacy sites.
Education: BA in Design.
"""

resume_3 = """
Name: Charlie Davis
Email: charlie@example.com
Summary: Full Stack Developer with AI experience.
Skills: Python, React, LangChain, OpenAI API, Vector Databases, Node.js.
Experience:
- AI Engineer at AI Labs (2022-Present): Building RAG pipelines.
- Full Stack Dev at DevHouse (2018-2022): React + Node.js apps.
Education: MS in AI, Stanford.
"""

def create_resumes():
    with open(f"{RESUMES_DIR}/alice_backend.txt", "w", encoding="utf-8") as f:
        f.write(resume_1)
    with open(f"{RESUMES_DIR}/bob_frontend.txt", "w", encoding="utf-8") as f:
        f.write(resume_2)
    with open(f"{RESUMES_DIR}/charlie_ai.txt", "w", encoding="utf-8") as f:
        f.write(resume_3)
    print("Resumes created.")

if __name__ == "__main__":
    create_resumes()
