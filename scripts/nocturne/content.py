"""Every word on the cards. Claims come from Shahira's CV and her public repositories.

Edit here, then run `python scripts/render.py`.
"""

USERNAME = "shahirahere5"
NAME = "SHAHIRA KHAN"
HEADLINE = "Building intelligent systems."
FOCUS = ["Full Stack Development", "AI Engineering", "Agentic Systems"]

PROJECTS = [
    dict(slug="blindspot", title="Blindspot AI", kind="Multi-agent RAG",
         line="Six AI agents and a moderator debate a document to surface its blind spots.",
         stack=["Python", "FastAPI", "Groq", "React"],
         url="https://github.com/shahirahere5/Blindspot-AI", where="github.com/shahirahere5/Blindspot-AI"),
    dict(slug="zapmind", title="ZapMind", kind="Marketing web app",
         line="A data-driven site where new service and industry pages need no code changes.",
         stack=["React", "Vite", "Tailwind CSS"],
         url="https://github.com/shahirahere5/zapmind-ai", where="github.com/shahirahere5/zapmind-ai"),
    dict(slug="mindhaven", title="MindHaven", kind="AI mental-health app",
         line="Journaling with a Gemini-powered chatbot that finds patterns in how you feel.",
         stack=["React", "TypeScript", "Supabase", "Gemini"],
         url="https://github.com/shahirahere5/mind-haven-final", where="github.com/shahirahere5/mind-haven-final"),
]

# grouped stack: (group, [(icon key, label)])
STACK = [
    ("Languages", [("javascript", "JavaScript"), ("typescript", "TypeScript"), ("python", "Python"),
                   ("c", "C"), ("cplusplus", "C++")]),
    ("Frameworks", [("react", "React"), ("nodedotjs", "Node.js"), ("fastapi", "FastAPI")]),
    ("Data & tools", [("postgresql", "PostgreSQL"), ("mongodb", "MongoDB"), ("git", "Git")]),
]
