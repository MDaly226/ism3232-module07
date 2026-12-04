# ism3232-module07

# Wonder — Order Invoice Assistant

**Author:** Michael Daly  
**Course:** ISM3232 — Capstone Project  
**Development Started:** November 22, 2026  
**Last Updated:** December 4, 2026  
**Current Version:** Week 15 — Streamlit Application

# I forgot
I Forgot to update my readme so I'm trying to enter everything up until now (12/4), moving forward I will remember to add onto it.

## Project Overview

Wonder is an accounting assistant designed to streamline the order invoice process for a fictional window and door installation company.

The current business process requires accounting employees to manually retrieve customer information, contract details, change orders, and payment records from MarketSharp and enter them into an Excel invoice template. This process is time-consuming and creates opportunities for financial discrepancies.

Wonder helps accounting staff retrieve job information, calculate financial balances, identify discrepancies, and request financial corrections through a conversational interface while maintaining human oversight.

The application currently uses a simulated MarketSharp database containing fictional customer and construction job records. The long-term goal is to automate invoice preparation and delivery while maintaining financial accuracy.

## Current Features

- Construction job status lookups.
- Contract, change order, and payment information retrieval.
- Contract total and remaining balance calculations.
- Financial discrepancy detection.
- Preliminary invoice summaries.
- Financial correction requests requiring staff approval.
- Correction request status lookups.
- Staff approval and rejection of requests.
- Manual contract total corrections.
- Construction job status reporting.
- Local AI integration through Ollama.
- Keyword-based functionality and automatic model fallback.
- Terminal and Streamlit web interfaces.
- Persistent financial records using SQLite.

## Business Rules

Wonder follows several financial and operational requirements.

### Financial Calculations

- Calculated contract total = original contract amount + existing change order adjustments.
- Total payments = sum of recorded payments.
- Remaining balance = calculated contract total − total payments.
- A financial discrepancy exists when the calculated and recorded contract totals do not match.

Financial amounts are stored as integer cents in the database to maintain calculation accuracy.

### Final Invoice Eligibility

A final invoice is intended to be eligible only when all three conditions are met:

1. The construction job is completed.
2. The remaining balance is zero.
3. The calculated and recorded contract totals match.

If these requirements are not met, Wonder may provide a preliminary financial summary but should not authorize a final invoice.

### Staff Approval and Human Handoff

Wonder can submit financial correction requests but cannot approve its own requests. Staff members must review and approve or reject proposed corrections.

Sensitive matters involving fraud, refunds, chargebacks, disputes, unauthorized charges, or legal issues are referred to human staff.

## Development History

### November 22, 2026 — Week 13: Proposal and Database Design

The initial development stage focused on identifying the business problem, defining the project scope, and establishing the database structure.

Completed:

- Created the project proposal in `PROPOSAL.md`.
- Identified opportunities to automate the invoice preparation process.
- Selected a simulated MarketSharp database.
- Established financial calculations and invoice eligibility requirements.
- Defined financial correction and staff approval procedures.
- Reviewed the existing Excel invoice template.
- Created `schema.sql` with fictional customer and financial records.

The database was organized into six tables:

| Table | Purpose |
|---|---|
| `customers` | Customer information |
| `jobs` | Construction job and contract information |
| `order_items` | Products and services |
| `existing_change_orders` | Contract adjustments |
| `payments` | Recorded payments |
| `change_requests` | Pending and reviewed financial corrections |

### November 27, 2026 — Week 14: Database Tools and Assistant

This stage focused on turning the project proposal into a functional Python application.

Completed:

- Developed database lookup and modification functions.
- Created the `InvoiceTools` class.
- Implemented job status and financial summary tools.
- Implemented contract total correction requests.
- Developed staff approval and rejection functionality.
- Integrated a local Ollama model.
- Added keyword-based and fallback models.
- Established assistant instructions and human handoff rules.
- Created a terminal-based interface in `main.py`.
- Developed automated tests for database operations, tools, and assistant behavior.
- Named the assistant Wonder.

Financial calculations and database operations were separated from the AI model to improve accuracy and maintain control over financial changes.

### December 4, 2026 — Week 15: Streamlit Application

This stage focused on improving usability by introducing a browser-based interface.

Completed:

- Created the Streamlit application in `app.py`.
- Added Chat and Staff tabs.
- Added model selection through the sidebar.
- Implemented conversation history using Streamlit session state.
- Added pending request approval and rejection controls.
- Added a construction job records table.
- Added a job status report.
- Added a manual contract total correction form.
- Added three automated database tests.
- Successfully reached 26 passing automated tests.

The following database functions were introduced:

| Function | Purpose |
|---|---|
| `jobs_by_status()` | Counts construction jobs by status |
| `set_contract_total()` | Updates a selected recorded contract total |
| `job_ids()` | Provides job IDs for the correction form |

Manual testing also identified inconsistencies in how the AI interpreted financial calculations, converted dollars into cents, and determined invoice eligibility. The assistant instructions were updated to improve these responses.

#### Financial Correction Testing

Job J1003 was used to exercise the financial correction workflow.

| Financial Information | Before | After |
|---|---:|---:|
| Calculated Contract Total | $17,500 | $17,500 |
| Recorded Contract Total | $17,000 | $17,500 |
| Payments Received | $5,000 | $5,000 |
| Remaining Balance | $12,500 | $12,500 |
| Financial Discrepancy | $500 | $0 |

The corrected financial information was verified using both the AI and keyword models.

Refreshing the browser cleared the conversation history while preserving the corrected database records.

Although the discrepancy was resolved, J1003 remained ineligible for a final invoice because the job was still in progress and had an outstanding balance.

## Project Structure

| File | Description |
|---|---|
| `README.md` | Project documentation and development history |
| `PROPOSAL.md` | Original project proposal |
| `schema.sql` | Database structure and sample records |
| `database.py` | Database operations and financial record management |
| `tools.py` | Accounting tools available to Wonder |
| `agent.py` | Assistant logic and tool interactions |
| `settings.py` | Application configuration and AI instructions |
| `ollama_model.py` | Local AI model integration |
| `keyword_model.py` | Rule-based responses without AI |
| `fallback_model.py` | Model fallback functionality |
| `main.py` | Terminal-based interface |
| `app.py` | Streamlit web interface |
| `tests/` | Automated application tests |

## Technologies Used

- Python
- SQLite and SQL
- Streamlit
- Ollama
- Pytest
- Ruff
- Git and GitHub
- Windows Subsystem for Linux (WSL)

## Running the Application

Navigate to the project directory and activate the virtual environment:

```bash
cd ~/ism3232/module07_final_project
source .venv/bin/activate
```

Run the terminal application:

```bash
python main.py
```

Or launch the Streamlit interface:

```bash
streamlit run app.py
```

Open `http://localhost:8501` in a web browser.

To use the AI model, start Ollama if it is not already running:

```bash
ollama serve
```

The Streamlit sidebar allows users to switch between the course model and keyword-only functionality.

## Example Interactions

- What is the status of job J1001?
- Can I get an invoice for J1003?
- What is the remaining balance for J1003?
- Why can't a final invoice be generated for J1003?
- Please submit a contract total correction request for job J1003 with a new recorded contract total of 1750000 cents.

Financial correction requests submitted through the assistant can be reviewed in the Staff tab.

## Testing and Code Quality

Run the automated tests:

```bash
pytest -q
```

Run the complete formatting, code quality, and testing process:

```bash
ruff format . && ruff check . && pytest -v
```

**Latest confirmed testing results — December 4, 2026:**

- 26 automated tests passed.
- Both AI and keyword models tested.
- Financial discrepancy detection verified.
- Manual financial corrections verified.
- Corrected database records verified after browser refresh.
- Streamlit Chat and Staff interfaces tested.

Automated tests are designed to run without requiring Ollama.

## Known Limitations and Future Development

The following improvements were identified during development and testing on December 4, 2026, and have been deferred to future development.

| Improvement | Description |
|---|---|
| Invoice Eligibility | Enforce all invoice eligibility requirements directly through Python business logic. |
| Currency Conversion | Move AI dollar-to-cent conversions into validated Python functions. |
| Financial Response Validation | Prevent incorrect AI interpretations of accurate financial data. |
| Tool Argument Handling | Improve how the AI supplies validated arguments to accounting tools. |
| Keyword Model | Communicate all final invoice eligibility requirements. |
| Automated Testing | Expand coverage of financial rules and invalid requests. |
| Staff Security | Introduce authentication and role-based access controls. |
| Staff Interface | Improve financial formatting, filtering, and correction history. |
| Invoice Generation | Generate Excel invoices using the existing company template. |
| Invoice Delivery | Automate invoice delivery after financial validation. |
| MarketSharp Integration | Explore integration with the live business platform. |
| Change Orders | Expand the application to support new construction change orders. |

## Data Privacy

Wonder is a classroom proof of concept using fictional customer and financial records. It does not connect to a live MarketSharp environment or collect sensitive payment card information.

The current Staff interface does not include authentication and is not intended for production use.

## Project Status

As of December 4, 2026, Wonder is a functional accounting assistant prototype with database tools, financial discrepancy detection, staff correction workflows, and both terminal and graphical interfaces.

Future development will focus on strengthening financial business rules, improving reliability, and expanding invoice automation capabilities.

**Development is ongoing.**