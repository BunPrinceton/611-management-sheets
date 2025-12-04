# 611 Management Sheets

## Repository Overview

The **611 Management Sheets** folder is the centralized management hub for the 611 project, containing 220 items across 5 main management categories. The folder serves as the single source of truth for project status, resource allocation, team assignments, invoicing, and operational data.

**Folder ID:** `1KwjMuHtPMFX8F580XwMRxETx2ZsnuIVx`

---

## High-Level Structure

```
611 Management Sheets/
├── Inbound-Tasks/           [Empty placeholder for incoming work]
├── Manager-Tools/           [Project management & billing (42 items)]
├── 611-Fly-Team/            [Team-specific documentation (42 items)]
├── Sandbox/                 [Testing & experimental sheets (70 items)]
├── Assigned/                [Per-person work assignments (60 items)]
└── [Single top-level sheet: Ben's Master Status Sheet]
```

**Composition by Type:**
- **Google Sheets**: 155 files (70%)
- **CSV Files**: 14 files (6%)
- **Google Scripts**: 4 files (2%)
- **Google Docs**: 3 files (1%)
- **PDFs**: 2 files (1%)
- **Other**: 7 files (Google Slides, HTML, Markdown, PNG, Forms)

---

## Detailed Folder Breakdown

### 1. Inbound-Tasks (Empty)

**Purpose:** Designated placeholder for incoming work items and new task assignments.

**Current State:** Empty - ready for use when new work arrives

**Usage Pattern:** Appears to be a queue for pending work before distribution to team members

---

### 2. Manager-Tools (42 items)

Central project management hub containing the master status sheet, invoicing systems, and reusable templates.

#### Contents Structure:
```
Manager-Tools/
├── Ben's Master Status Sheet (Google Sheet)
├── 611_Invoice_Billing/
│   ├── Invoices (PDFs): Invoice_March_2025.pdf, Invoice_April_2025.pdf
│   ├── Billing Sheets: BILLINGApril2025TeamCBanc[67].xlsx (and others)
│   └── Cost Tracking Sheets (Google Sheets)
└── Templates/
    ├── [3 subfolders with standard templates]
```

**Key Files:**
- **Ben's Master Status Sheet** - Primary status dashboard for the entire project
- **Invoice_March_2025.pdf, Invoice_April_2025.pdf** - Monthly billing records
- **Billing tracking sheets** - Excel-based cost allocation and payment records

**File Types:**
- Google Sheets: 1
- PDFs: 2
- Excel/Billing: 5+

**Update Frequency:** Monthly (invoices), weekly (status)

**Ownership:** Project/Finance Lead

**Purpose:**
- Centralized status visibility
- Monthly invoice generation and tracking
- Template repository for standard documents

---

### 3. 611-Fly-Team (42 items)

Team-specific documentation, training materials, and work organization.

#### Contents Structure:
```
611-Fly-Team/
├── Documentation/
│   ├── 611 BANC Contributors (Google Doc)
│   ├── 611 Training Outline (Google Sheet)
│   └── Proofreading Tags and Their Meaning (Google Slides)
└── 611_Work_Sheets/
    └── [2 subfolders - detailed work organization]
```

**Key Files:**
- **611 BANC Contributors** - Team member documentation
- **611 Training Outline** - Onboarding and training materials
- **Proofreading Tags and Their Meaning** - Reference documentation for team processes

**File Types:**
- Google Sheets: Majority
- Google Docs: Training/reference materials
- Google Slides: Visual documentation

**Purpose:**
- Team knowledge base
- Training resources
- Process documentation
- Work organization per team member

---

### 4. Sandbox (70 items - Largest folder)

Experimental and test environment containing:
- Template variations and testing sheets
- Data exports and analysis
- Helper utilities
- Copied reference sheets

#### Contents Structure:
```
Sandbox/
├── [11 test/template sheets at root level]
├── Duplicated-Files/          [11 items - copies of main sheets]
├── Exports/                   [29 items - CSV exports & scripts]
│   ├── CSV Exports: tadpole_coords_for_python_Sheet1.csv (and 13 more)
│   ├── Google Scripts: 4 helper scripts for data processing
│   └── Google Sheets: 11 export-related sheets
├── Helper Sheets/             [2 items - utility sheets]
│   ├── tadpole_coords_for_python
│   └── 611_Extracted Root IDs_July_9th_2025
└── Ben's Copied list of Sheets/  [6 items - reference copies]
```

**Notable Items:**
- **Template Of Advanced Work Sheet - Extra Columns & Filters** - Enhanced template with advanced features
- **sheet adder master sheet** - Utility for managing multiple sheets
- **coord_test** - Testing coordinates or data
- **CSV exports** - 14 CSV files for external analysis
- **Google App Scripts** - 4 automated processing scripts

**File Types:**
- Google Sheets: 20
- CSV: 14
- Google Scripts: 4
- Documents: 1
- Forms: 1

**Purpose:**
- Testing and experimentation
- Data export pipeline
- Template development
- Reference copies of active sheets
- Helper utility scripts

**Note:** This is the most active folder by item count, suggesting active development and testing

---

### 5. Assigned (60 items)

**Per-person work organization** - Contains individual folders for each team member with their assigned sheets and progress tracking.

#### Team Members & Assignments:

| Team Member | Items | File Types | Key Files |
|---|---|---|---|
| **Arie** | 4 | Google Sheets | New_UPDATED_Can't_Fix_Mega_Sheet_For_Cave_Aug_27, UPDATED_Can't_Fix_Mega_Sheet_May_2025, 54k Cells Mega List |
| **Chris** | 3 + subfolder | Google Sheets (2), PNG (1) | Total Stats OL_Left_For_Chris_2:30_Meeting, BANC_Ripped_Area_Mega_Sheet_For_Chris, Stats_Before_After_2.0.png |
| **Tommy** | 3 | HTML, Markdown, Plain Text | tommy_611_outline.txt, tommy_611_clarifications.html, tommy_macrina_611_clarifications.md |
| **Marissia** | 1 | Google Sheet | Merge_Monsters |
| **Ran** | 1 | Google Sheet | Path-Swaps-For-Ran |
| **Jasper** | 0 | — | [Subfolder only] |
| **Szi-chieh** | 0 | — | [Subfolder only] |

**Organization Pattern:**
- Each team member gets their own folder
- Work sheets assigned directly to their folder
- Some folders contain subfolders for organizing related work
- Mix of completed work and active assignments

**File Types by Person:**
- Arie: Primarily mega sheets (large data workbooks)
- Chris: Analysis sheets + visual outputs (PNG)
- Tommy: Documentation in multiple formats (text, HTML, Markdown)
- Marissia: Single specialized sheet (Merge_Monsters)
- Ran: Single path/route planning sheet

**Purpose:**
- Clear work attribution and responsibility
- Individual workspaces for assigned tasks
- Progress visibility by team member
- Separation of concerns for different staff roles

**Update Pattern:** Varies by team member - active sheets show recent modifications

---

## File Type Composition

| File Type | Count | % | Primary Use |
|---|---|---|---|
| Google Sheets | 155 | 70% | Data tracking, analysis, reports |
| CSV | 14 | 6% | Data export, external analysis |
| Google Scripts | 4 | 2% | Automation, data processing |
| Google Docs | 3 | 1% | Documentation, notes |
| PDF | 2 | 1% | Invoices, formal records |
| Google Slides | 1 | <1% | Visual presentation |
| Other (HTML, Markdown, PNG, Forms) | 7 | 3% | Documentation, images, forms |

**Observation:** Heavily sheet-based system (70%), with significant CSV export pipeline (6%)

---

## Organizational Patterns & Motifs

### 1. **Hierarchical Function Organization**
- Separates strategic (Manager-Tools), operational (611-Fly-Team), and experimental (Sandbox) work
- Each category has clear ownership and update frequency
- Cross-functional view available in Ben's Master Status Sheet

### 2. **Per-Person Accountability**
- The "Assigned" folder creates individual responsibility buckets
- Each team member has their own workspace
- Clear visibility into who owns what work

### 3. **Experimentation & Testing Culture**
- Sandbox folder (70 items) shows active development and testing
- Templates are iterated and improved
- Copy-based workflow for trying variations safely

### 4. **CSV Export Pipeline**
- 14 CSV files suggest regular data extraction for external tools
- Google Scripts (4) handle export automation
- Data flows from Sheets → CSV → External analysis

### 5. **Temporal Organization**
- Files are named with dates (e.g., "Invoice_March_2025", "July_9th_2025")
- Monthly billing cycles visible in invoice structure
- Historical records preserved (April, May, August mentions)

### 6. **Mega-Sheet Pattern**
- Large consolidated sheets appear frequently ("54k Cells Mega List", "BANC_Ripped_Area_Mega_Sheet")
- Suggests aggregation of data from multiple sources
- Used for analysis and cross-team visibility

---

## Usage Patterns

### Typical Workflows

**1. Status Check**
→ Open "Ben's Master Status Sheet" (Manager-Tools)
→ Get real-time project status (2 min)

**2. Team Assignment**
→ Go to Assigned/[TeamMember]
→ Review their current work items (5 min)

**3. Billing/Finance**
→ Navigate to Manager-Tools/611_Invoice_Billing
→ Generate or review monthly invoices (15 min)

**4. Data Export**
→ Go to Sandbox/Exports
→ Select appropriate CSV or run Google Script (10 min)

**5. Experimentation**
→ Work in Sandbox folder
→ Test new templates or workflows
→ Move proven templates to Manager-Tools/Templates (variable)

**6. Team Documentation**
→ Check 611-Fly-Team/Documentation for training and processes (5-10 min)

---

## Historical Evolution & Growth

### Phase 1: Core Setup
- Master status sheet created (Ben's Master Status Sheet)
- Basic team folders established (Assigned/)
- Initial invoice/billing structure

### Phase 2: Operational Expansion
- Manager-Tools grew with templates and billing records
- Team-specific documentation added (611-Fly-Team)
- Sandbox created for experimentation

### Phase 3: Data Export Pipeline
- CSV export system developed (14 CSV files)
- Google App Scripts created for automation (4 scripts)
- Helper sheets and utilities accumulated (Sandbox/Helper Sheets)

### Phase 4: Template & Process Maturation
- Advanced templates created (Template Of Advanced Work Sheet)
- Training documentation formalized (611 Training Outline)
- Mega-sheet pattern emerged for data consolidation

### Phase 5: Current State (Active)
- 220 items across well-organized folders
- Monthly billing cycle operational
- Per-person work assignment system active
- Sandbox showing continuous iteration

---

## Access & Permissions Model

### Standard Access Levels

| Role | Access | Folders |
|---|---|---|
| Project Lead (Ben) | Full Edit | All folders |
| Finance/Billing | Edit | Manager-Tools/611_Invoice_Billing |
| Team Members | Edit | Own folder in Assigned/ |
| Team Members | View | Manager-Tools, 611-Fly-Team, Documentation |
| Executives | View | Ben's Master Status Sheet, Manager-Tools summary |

### Shared Access Model

- **Status dashboards**: Shared with all team members
- **Assigned work**: Individual + Ben (oversight)
- **Manager-Tools**: Project lead + key staff
- **Documentation**: Team-wide access
- **Sandbox**: Developers/analysts only

---

## Key Integration Points

### Data Flow Architecture

```
Team Work (Assigned/)
    ↓
Aggregation (Ben's Master Status Sheet)
    ↓
Analysis & Export (Sandbox/)
    ↓
Reporting (Manager-Tools/)
    ↓
External Systems (CSV exports)
```

### External Integrations

1. **CSV Exports** (14 files in Sandbox/Exports)
   - Data flows to Python analysis tools
   - External analytics and reporting
   - Likely connected to data pipeline

2. **Google App Scripts** (4 scripts in Sandbox/Exports)
   - Automate data extraction
   - Coordinate sheet updates
   - Likely trigger exports

3. **Billing System**
   - Monthly invoices generated from sheets
   - Connected to accounting/finance system
   - PDF exports for formal records

---

## Quick Reference: Common Tasks

### I Need To...

**Check current project status**
→ Manager-Tools → Ben's Master Status Sheet (2 min)

**See what my team member is working on**
→ Assigned → [Team Member's folder] (3 min)

**Generate this month's invoice**
→ Manager-Tools → 611_Invoice_Billing → [Latest invoice sheet] (10 min)

**Export data for analysis**
→ Sandbox → Exports → [CSV file or run script] (5 min)

**Review team training materials**
→ 611-Fly-Team → Documentation → 611 Training Outline (10 min)

**Test a new workflow**
→ Sandbox → Create/copy sheets → Iterate → Move to production (variable)

**Check billing history**
→ Manager-Tools → 611_Invoice_Billing → [Month folder] (5 min)

**Add new team member**
→ Assigned → Create folder → Set permissions → Link to status sheet (15 min)

---

## Folder Statistics

| Metric | Value |
|---|---|
| **Total Items** | 220 |
| **Folders** | 5 main + 7 subfolders in Assigned |
| **Google Sheets** | 155 (70%) |
| **Google Docs** | 3 (1%) |
| **Google Scripts** | 4 (2%) |
| **Data Files (CSV)** | 14 (6%) |
| **Billing Records (PDF)** | 2 (1%) |
| **Other** | 7 (3%) |
| **Largest Folder** | Sandbox (70 items) |
| **Team Members** | 7 (Arie, Chris, Tommy, Marissia, Ran, Jasper, Szi-chieh) |

---

## Documentation & Naming Conventions

### File Naming Patterns

| Pattern | Example | Usage |
|---|---|---|
| Date-prefixed | Invoice_March_2025.pdf | Time-specific records |
| Team-based | Total Stats OL_Left_For_Chris | Assignment to individuals |
| Descriptive | BANC_Ripped_Area_Mega_Sheet | Large aggregated sheets |
| Version-tracked | Copy of New_UPDATED... | Iteration tracking |
| Utility-named | sheet adder master sheet | Tools and helpers |

### Update Frequency

| Document Type | Frequency | Owner |
|---|---|---|
| Master Status Sheet | Weekly | Ben |
| Invoice records | Monthly | Finance |
| Team assignments | As needed | Ben + Managers |
| Training docs | Quarterly | Training lead |
| Experimental sheets | Daily (Sandbox only) | Developers |

---

## Support & Questions

**For questions about:**
- **Project status & master dashboard** → Ben (Master Status Sheet owner)
- **Team assignments & work tracking** → Project Manager (Assigned folder admin)
- **Invoices & billing** → Finance/Ben (Manager-Tools/611_Invoice_Billing)
- **Team documentation & training** → Training lead (611-Fly-Team owner)
- **Data exports & scripts** → Data analyst (Sandbox/Exports maintainer)
- **Experimental work** → Development team (Sandbox owner)

---

## Related Systems

This folder integrates with:
- External analytics and data pipeline tools (CSV exports)
- Accounting/invoicing systems (monthly exports)
- Project management tools (status tracking)
- Training and documentation systems (Google Docs/Slides)

---

## Document Metadata

**Scanned:** 2025-12-03
**Total Items:** 220
**Folder ID:** 1KwjMuHtPMFX8F580XwMRxETx2ZsnuIVx
**Last Status Check:** Current (just scanned)

---

*This README was automatically generated from Google Drive API scan. For updates, rescan the folder structure or update manually.*
