# Company Classification & Filter

Classify every employer before ranking and show the type in results.

| Type | Meaning | Examples (not exhaustive) |
|---|---|---|
| **Product** | Builds and sells its own software/platform/app | Flipkart, Swiggy, Zomato, Razorpay, PhonePe, CRED, Zerodha, Groww, Meesho, Freshworks, Zoho, Postman, BrowserStack, Atlassian, Microsoft, Google, Adobe, Salesforce, Intuit, SAP Labs, ServiceNow, Uber |
| **Startup** | Funded startup whose core business is its own product (Seed to Series E) | Any startup with a product site, pricing or app |
| **GCC** | Global Capability Centre building its parent's own products | Walmart Global Tech, Target, Lowe's, American Express, Goldman Sachs, JPMorgan, Visa, Mastercard |
| **AI lab / research** | Model builders, AI-first companies, research arms | Sarvam, Krutrim, and AI-first startups |
| **Services** | Delivers projects for clients ("client location", "deputed", "billable") | TCS, Infosys, Wipro, HCLTech, Tech Mahindra, Cognizant, Accenture, Capgemini, LTIMindtree, Mphasis, Hexaware, Persistent, NTT Data, EPAM, Thoughtworks, Publicis Sapient, Nagarro |
| **Consulting** | Strategy/Big-4/advisory, incl. tech & AI consulting practices | Deloitte, EY, KPMG, PwC, McKinsey QuantumBlack, BCG X, Bain, ZS, Fractal, Tiger Analytics, Mu Sigma, LatentView |
| **Staffing** | Recruitment agency, C2H, third-party payroll, "hiring for our client" | Randstad, TeamLease, Quess, Adecco, ManpowerGroup, Xpheno, Careernet, small consultancies |
| **Unverified** | Couldn't classify confidently | — |

## Filter settings (in `DATA_DIR/profile.md`)
```
company_types:            # keep | fallback | drop
  product: keep
  startup: keep
  gcc: keep
  ai_lab: keep
  consulting: fallback
  services: fallback
  staffing: drop
allow_companies: []       # always keep
block_companies: []       # always drop
```
- **keep**: ranked in the main table.
- **fallback**: listed in a separate short "Fallback options" section below the main results (max 5), never ranked above kept jobs.
- **drop**: removed. Report the count so the user knows the filter ran.

Setup asks the user about these once. Defaults above suit most product-focused candidates; flip `services`/`consulting` to `keep` for people targeting them.

## Edge cases
- Agency post that **names** the employer ("for Swiggy via Xpheno") → classify by the employer, note "via agency". Unnamed client ("a leading MNC") → Staffing.
- Contract / C2H at a product company → keep, mark "Contract".
- Big tech with a services arm (IBM, Oracle, SAP, Microsoft): product/engineering roles = Product; consulting-arm roles = Consulting.
- Unknown company: check its site or LinkedIn page. Product signals: pricing page, app, "our platform". Services signals: "clients", "offshore delivery", "staff augmentation". Still unclear → Unverified. Never state a guess as fact.
