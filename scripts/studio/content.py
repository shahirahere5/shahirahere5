"""All the words on the cards. Every claim comes from Shahira's public repositories.

Edit here, then run `python scripts/render.py`.
"""

USERNAME = "shahirahere5"
NAME = ("Shahira", "Khan")
TAGLINE = "Frontend developer & CS student."
SCHOOL = "FAST NUCES Karachi"
TAGLINE_2 = "I design interfaces, then build them, with AI in the loop."

PALETTE = [("ink", "#1B1A2E"), ("coral", "#FF5B3A"), ("lilac", "#8F7CFF"), ("mint", "#22B98A"), ("sun", "#FFC53D")]

# component sheet: (row label, variant, items)
STACK = [
    ("Interface", "solid", ["React", "TypeScript", "Tailwind CSS", "Vite", "Framer Motion", "HTML & CSS"]),
    ("State & data", "outline", ["Zustand", "TanStack Table", "React Hook Form", "Zod", "Recharts", "dnd-kit"]),
    ("AI & backend", "tag", ["Python", "FastAPI", "Pydantic", "Groq", "Jupyter"]),
    ("Foundations", "ghost", ["C", "C++", "Assembly", "Data Structures", "OOP"]),
]

PROJECTS = [
    dict(slug="northwind-crm", mock="crm", title="Northwind CRM",
         url="https://github.com/shahirahere5/AutoDealership-CRM", where="github.com/shahirahere5/AutoDealership-CRM",
         line="A dealership CRM prototype: kanban pipeline, data grid, dashboard and guided tours, in strict TypeScript.",
         stack=["React", "TypeScript", "Zustand", "TanStack Table", "dnd-kit"]),
    dict(slug="zapmind-ai", mock="landing", title="ZapMind AI",
         url="https://zapmind-ai.vercel.app", where="zapmind-ai.vercel.app",
         line="A live marketing site for an AI agency, with animated sections, a client marquee and FAQs.",
         stack=["React", "Tailwind CSS", "Framer Motion", "Vercel"]),
    dict(slug="blindspot-ai", mock="debate", title="Blindspot AI",
         url="https://blindspot-ai-bqj7.vercel.app", where="blindspot-ai-bqj7.vercel.app",
         line="Hackathon team project: six AI agents and a moderator debate a document to find its blind spots.",
         stack=["React", "FastAPI", "Groq", "Pydantic"]),
    dict(slug="bitebuddy", mock="ab", title="BiteBuddy",
         url="https://github.com/shahirahere5/BiteBuddy", where="github.com/shahirahere5/BiteBuddy",
         line="A food-ordering app built twice, Theme A and Theme B, to study how visual complexity shapes attention.",
         stack=["React", "Vite", "UX research"]),
]

ALSO = [
    ("AI onboarding assistant", "https://github.com/shahirahere5/frontend-ai-capstone", "capstone, vague vs precise AI prompting"),
    ("Log analyzer", "https://github.com/shahirahere5/log-analyzer", "Python, parses and summarises server logs"),
    ("Study schedule optimizer", "https://github.com/shahirahere5/SMART-STUDY-SCHEDULE-OPTIMIZER", "C++, topological sort + max-heap"),
    ("UN voting system", "https://github.com/shahirahere5/UN-VOTING-SYSTEM", "C, menu-driven voting simulation"),
    ("Typing speed tester", "https://github.com/shahirahere5/TYPING-SPEED-TESTER", "Assembly"),
    # Haven Mind is off until its deployment is back up. To show it, uncomment this line and the
    # matching <!-- Haven Mind --> line in README.md.
    # ("Haven Mind", "https://haven-mind-umber.vercel.app", "mental-health app: journal, mood tracking, AI chatbot"),
]

# contact buttons in "Say hi": (slug, label, value, url, variant)
LINKS = [
    ("linkedin", "LinkedIn", "in/shahira-khan", "https://www.linkedin.com/in/shahira-khan-558547310/", "solid"),
    ("email", "Email", "shahirayyyy@gmail.com", "mailto:shahirayyyy@gmail.com", "outline"),
    ("github", "GitHub", "@shahirahere5", "https://github.com/shahirahere5", "tag"),
]
