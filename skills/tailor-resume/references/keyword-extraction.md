# Keyword Extraction & Match Report

## Extraction
1. Split the JD into sections: title, about, responsibilities, requirements, preferred, benefits.
   Ignore benefits and company boilerplate.
2. Pull noun phrases for: hard skills/tools, platforms, methodologies, certifications, domain terms,
   role titles, and measurable responsibilities (e.g. "own end-to-end delivery").
3. Normalize synonyms but keep JD spelling for output: JS→JavaScript, k8s→Kubernetes, ML→Machine
   Learning, PBI→Power BI.
4. Weight: in title ×3, in requirements ×2, repeated ×(count), preferred ×1.

## Match report format (markdown)

### <Role> — <Company>
**ATS keyword match:** before XX% → after YY%

| Keyword | Priority | Status | Where used |
|---|---|---|---|
| Kubernetes | Must | Added (rephrased) | Summary, Skills, Exp bullet 2 |
| GCP | Must | Missing | — |

**Gaps & honest fixes**
- GCP (must-have): no evidence in resume. Option: mention AWS depth; take Google Cloud Associate
  Cloud Engineer; prepare a transfer story for interview.

**Recommendation:** Apply / Apply with cover letter addressing gaps / Low fit — skip.
(Low fit = must-have match < 50%.)
