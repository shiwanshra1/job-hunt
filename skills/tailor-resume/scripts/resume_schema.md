# content.json schema for build_resume.py

{
  "name": "Firstname Lastname",
  "headline": "Senior Data Analyst | SQL · Power BI · Python",
  "contact": ["+91 98xxxxxxxx", "name@email.com", "Bengaluru", "linkedin.com/in/handle"],
  "summary": "3–4 line paragraph",
  "skills": [ {"label": "Languages", "items": "Python, SQL"} ],
  "experience": [
    {"title": "Data Analyst", "company": "Company", "location": "Bengaluru",
     "dates": "Jan 2023 – Present", "bullets": ["...", "..."]}
  ],
  "projects": [ {"name": "Project", "tech": "Python, Airflow", "bullets": ["..."]} ],
  "certifications": ["AWS Certified Cloud Practitioner (2024)"],
  "achievements": ["Top Rookie Award — ..."],
  "headings": {"skills": "Core Technical Skills", "projects": "Key Projects"},
  "education": [ {"degree": "B.E. Computer Science", "school": "College", "dates": "2016 – 2020", "details": "CGPA 8.1"} ]
}

All sections except name/contact are optional; empty sections are skipped.

`headings` overrides section titles to keep the master resume's own headings (keep them standard).
`education` items may also be plain strings. Dates print right-aligned on the title line.
`"compact": true` tightens margins, spacing and uses 9.5pt body to fit one page. Try it whenever output exceeds the master page count.
