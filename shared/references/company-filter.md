# Company Classification & Filtering

Classify every discovered employer before ranking and display its category in search output.

| Category | Definition | Representative Examples |
|---|---|---|
| **Product** | Builds and sells its own software product or platform | Flipkart, Swiggy, Zomato, Razorpay, PhonePe, CRED, Zerodha, Groww, Meesho, Freshworks, Zoho, Postman, BrowserStack, Microsoft, Google, Adobe, Intuit |
| **Startup** | Funded or bootstrapped product startup (Seed–Series E) | Startups with an own product site, app, or pricing |
| **GCC** | Global Capability Centre building parent-company products | Walmart Global Tech, Target, Lowe's, Goldman Sachs, JPMorgan, Visa, Mastercard, American Express |
| **AI Lab** | AI-first product companies, model builders, research labs | Sarvam, Krutrim, AI-native startups |
| **Services** | Client delivery, IT outsourcing, billable staffing projects | TCS, Infosys, Wipro, HCLTech, Tech Mahindra, Cognizant, Accenture, Capgemini, LTIMindtree, Mphasis, Persistent, EPAM, Nagarro |
| **Consulting** | Advisory, strategy, and analytics consulting practices | Deloitte, EY, KPMG, PwC, BCG X, McKinsey QuantumBlack, Bain, ZS, Fractal, Tiger Analytics, Mu Sigma, LatentView |
| **Staffing** | Recruiting agencies, C2H, third-party payroll, "hiring for our client" | Randstad, TeamLease, Quess, Adecco, ManpowerGroup, Xpheno, Careernet |
| **Unverified** | Insufficient evidence to classify reliably | — |

## Profile Defaults (`DATA_DIR/profile.md`)

```yaml
company_types:            # keep | fallback | drop
  product: keep
  startup: keep
  gcc: keep
  ai_lab: keep
  consulting: fallback
  services: fallback
  staffing: drop
allow_companies: []
block_companies: []
```

- **keep:** Included in the primary ranked table.
- **fallback:** Placed in a short secondary section below main results (max 5 rows).
- **drop:** Excluded completely; report total dropped count so the user sees the filter worked.

## Edge Cases
- Agency listing naming the real employer ("for Swiggy via Xpheno"): classify by the end employer and note `via agency`. Unnamed client ("a leading MNC"): classify as Staffing.
- Contract/C2H directly with a product company: keep and label `Contract`.
- Hybrid giants (IBM, Oracle, SAP): product engineering teams = Product; client delivery/consulting teams = Consulting/Services.
- Unknown companies: inspect the company website or LinkedIn profile for product signals (pricing, app, platform) vs services signals (client delivery, staff augmentation). If ambiguous, mark `Unverified`.
