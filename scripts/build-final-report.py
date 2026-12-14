# -*- coding: utf-8 -*-
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(r"c:\Users\a\OneDrive\Desktop\الطلاب\اسيل مبروك الرشيدي 202308711")
OUT_DIR = ROOT / "التقرير النهائي"
OUT_DIR.mkdir(exist_ok=True)
OUT = OUT_DIR / "Final_Report_Aseel_Alrashidi_202308711.docx"
LOGO = ROOT / "assets" / "img" / "logo.png"
FIG = OUT_DIR / "figures"

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.9)
section.bottom_margin = Inches(0.9)
section.left_margin = Inches(1)
section.right_margin = Inches(1)

style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(12)
style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
style.paragraph_format.space_after = Pt(8)

for i in range(1, 4):
    hs = doc.styles[f"Heading {i}"]
    hs.font.color.rgb = RGBColor(11, 31, 42)
    hs.font.name = "Times New Roman"
    hs.font.bold = True


def p(text="", *, center=False, bold=False, size=12, space_after=8):
    para = doc.add_paragraph()
    para.paragraph_format.space_after = Pt(space_after)
    para.paragraph_format.line_spacing = 1.5
    if center:
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = "Times New Roman"
    return para


def body(text):
    para = doc.add_paragraph(text)
    para.paragraph_format.first_line_indent = Inches(0.3)
    para.paragraph_format.line_spacing = 1.5
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return para


def bullets(items):
    for item in items:
        doc.add_paragraph(item, style="List Bullet")


def numbered(items):
    for item in items:
        doc.add_paragraph(item, style="List Number")


def figure(filename, caption, width=6.3):
    path = FIG / filename
    if not path.exists():
        raise FileNotFoundError(path)
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_after = Pt(4)
    para.add_run().add_picture(str(path), width=Inches(width))
    cap = doc.add_paragraph(caption)
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(12)
    for run in cap.runs:
        run.italic = True
        run.font.size = Pt(11)
        run.font.name = "Times New Roman"


def table(headers, rows):
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    t.style = "Table Grid"
    for i, h in enumerate(headers):
        t.rows[0].cells[i].text = h
        for p_ in t.rows[0].cells[i].paragraphs:
            for r in p_.runs:
                r.bold = True
    for r_i, row in enumerate(rows, start=1):
        for c_i, val in enumerate(row):
            t.rows[r_i].cells[c_i].text = str(val)
    doc.add_paragraph()


def page_break():
    doc.add_page_break()


# Cover
p("Kingdom of Saudi Arabia", center=True, bold=True, size=14)
p("Ministry of Education", center=True, bold=True, size=14)
p("University of Hail", center=True, bold=True, size=14)
p("College of Computer Science and Engineering", center=True, bold=True, size=13)
p("Department of Computer Science", center=True, bold=True, size=13)
p("المملكة العربية السعودية  |  وزارة التعليم  |  جامعة حائل", center=True, size=11)
p("كلية علوم وهندسة الحاسب الآلي  |  قسم علوم الحاسب", center=True, size=11)
p()
if LOGO.exists():
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.add_run().add_picture(str(LOGO), width=Inches(3.4))
p()
p("Final Report of:", center=True, size=14)
p("Government Projects Tracking Platform", center=True, bold=True, size=18)
p("Interactive Follow-up System for Hail Municipality", center=True, size=13)
p("منصة متابعة المشاريع الحكومية", center=True, bold=True, size=16)
p()
p("By", center=True, size=12)
p("Name: Aseel Mabrouk Al-Rashidi", center=True, bold=True, size=13)
p("الاسم: أسيل مبروك الرشيدي", center=True, size=12)
p("ID: 202308711", center=True, bold=True, size=13)
p("Major: Computer Science  |  التخصص: علوم حاسب", center=True, size=12)
p("Training Place: Hail Municipality – Digital Transformation Agency", center=True, size=12)
p("مكان التدريب: أمانة حائل – وكالة التحول الرقمي", center=True, size=12)
p("Faculty Advisor: ................................", center=True, size=12)
p()
p("November, 2026", center=True, bold=True, size=13)

page_break()
p("I", center=True, bold=True)
doc.add_heading("Acknowledgment", level=1)
body(
    "I thank Allah for enabling me to complete this cooperative training. I dedicate this work to my family for their patience and support throughout the training period. I also thank Hail Municipality and the Digital Transformation Agency for hosting my training, giving me the chance to observe real municipal project follow-up, and allowing me to propose a practical digital solution."
)
body(
    "I extend my appreciation to the agency staff who explained the current workflow, and to my faculty advisor for academic guidance. Any remaining shortcomings are my own, and I hope this platform becomes a useful starting point for more complete digital follow-up in the municipality."
)

page_break()
p("II", center=True, bold=True)
doc.add_heading("Abstract", level=1)
body(
    "Hail Municipality follows many projects across three agencies: Digital Transformation, Strategy, and Institutional Excellence. During cooperative training at the Digital Transformation Agency, it became clear that project follow-up is still largely manual. Status is collected through messages, spreadsheets, and meetings. There is no single governed platform, no live map of project locations, and no clear progress percentage or evaluation that managers can trust at a glance. Delay is noticed late, and projects that need a decision are mixed with projects that are on track."
)
body(
    "This report presents an interactive Government Projects Tracking Platform built for Hail Municipality. The system records announced projects for 2024, 2025, and 2026, shows each project on an interactive map, and displays progress percentage, status, expected completion date, location, photos, and follow-up notes. Automatic alerts highlight overdue, delayed, on-hold, and slow projects. An administrator from the agency can add and update records through a control panel. The public catalog is also published as a GitHub Pages preview for sharing."
)
body(
    "The platform was implemented with HTML, CSS, JavaScript, PHP, and MySQL, with Leaflet for the map. The work follows a waterfall approach: problem analysis, requirements, structure design, use cases, database design, interface implementation, and testing. The result is a governed, direct view of municipal projects instead of slow manual follow-up."
)
p("Keywords: Hail Municipality, Digital Transformation Agency, project tracking, interactive map, progress percentage, alerts, PHP, MySQL, use case, cooperative training", bold=True, size=11)

page_break()
p("III", center=True, bold=True)
doc.add_heading("Table of Contents", level=1)
contents = [
    "Acknowledgment .................................................. I",
    "Abstract .............................................................. II",
    "Table of Contents ............................................... III",
    "List of Tables ..................................................... IV",
    "List of Figures ................................................... V",
    "Chapter 1: Introduction ........................................ 1",
    "    1.1 About Hail Municipality .............................. 1",
    "    1.2 Vision, Mission, and Objectives .................. 1",
    "    1.3 Training Place ........................................... 2",
    "Chapter 2: Tasks and Experiences ....................... 3",
    "    2.1 Tasks and Responsibilities ........................ 3",
    "    2.2 Experiences .............................................. 4",
    "Chapter 3: The Coop Project ............................... 5",
    "    3.1 Introduction and Problem ......................... 5",
    "    3.2 Proposed Solution .................................... 6",
    "    3.3 Objectives, Users, and Scope ................... 6",
    "    3.4 Software and Timeline ............................. 7",
    "    3.5 Methodology and Requirements .............. 8",
    "    3.6 System Structure ...................................... 9",
    "    3.7 Use Cases (detailed) ............................... 10",
    "    3.8 Sequence, Class, and Database .............. 16",
    "    3.9 Interface Design ..................................... 18",
    "Chapter 4: Recommendations and Conclusion .. 20",
    "References ........................................................ 21",
]
for line in contents:
    p(line, size=12, space_after=2)

page_break()
p("IV", center=True, bold=True)
doc.add_heading("List of Tables", level=1)
for line in [
    "Table 3.1: System users and responsibilities",
    "Table 3.2: Functional requirements",
    "Table 3.3: Non-functional requirements",
    "Table 3.4: Use-case catalog",
    "Table 3.5: UC-03 View interactive map",
    "Table 3.6: UC-04 View project details",
    "Table 3.7: UC-05 View follow-up alerts",
    "Table 3.8: UC-08 Manage a project",
    "Table 3.9: Database tables",
    "Table 3.10: Projects table fields",
]:
    p(line, space_after=2)

page_break()
p("V", center=True, bold=True)
doc.add_heading("List of Figures", level=1)
for line in [
    "Figure 1.1: Organizational structure of Hail Municipality (agencies and departments)",
    "Figure 3.1: Waterfall methodology used in the coop project",
    "Figure 3.2: Organizational structure implemented in the platform",
    "Figure 3.3: Software architecture of the tracking platform",
    "Figure 3.4: Use case diagram (Viewer and Administrator)",
    "Figure 3.5: Sequence diagram — viewer opens a late project from the map",
    "Figure 3.6: Sequence diagram — administrator updates progress",
    "Figure 3.7: Class / module diagram",
    "Figure 3.8: Entity–relationship diagram",
    "Figure 3.9: Home page — interactive map, live alerts, and KPI cards",
    "Figure 3.10: Home page — catalog cards grouped by agency",
    "Figure 3.11: Project details — progress ring, photos, and follow-up banner",
    "Figure 3.12: Alerts page — projects that need a decision",
    "Figure 3.13: Agencies and departments (organizational structure screen)",
    "Figure 3.14: Administrator login",
    "Figure 3.15: Admin dashboard — overview",
    "Figure 3.16: Admin project list",
    "Figure 3.17: Admin form — update progress and follow-up data",
]:
    p(line, space_after=2)

# Chapter 1
page_break()
doc.add_heading("Chapter 1: Introduction", level=1)
doc.add_heading("1.1 About Hail Municipality (Amanat Hail)", level=2)
body(
    "Hail Municipality is the government authority responsible for municipal services, urban development, and quality of life in Hail Region. It was established in 1382 AH (1962 AD). In 1428 AH (2007 AD) its name became Amanah to reflect a wider mandate. The municipality works through specialized agencies and departments. This training took place in the Digital Transformation Agency, which digitizes services, platforms, data, digital infrastructure, and cybersecurity supporting the whole Amanah."
)
doc.add_heading("1.2 Vision, Mission, and Objectives", level=2)
p("Vision", bold=True)
body("Hail, the most beautiful: community well-being, a sustainable environment, and an attractive destination for investment and tourism.")
p("Mission", bold=True)
body("A smart, creative, and automated administration that delivers pioneering municipal services and raises quality of life.")
p("Main objectives related to this project", bold=True)
bullets([
    "Improve quality of life through better municipal services.",
    "Support Vision 2030 by moving from paper and scattered files to governed digital follow-up.",
    "Give leadership a direct view of project progress, status, and delay.",
    "Reduce time wasted in manual collection of updates from several agencies.",
])
doc.add_heading("1.3 Training Place", level=2)
body(
    "The cooperative training was completed at Hail Municipality, Digital Transformation Agency (أمانة حائل – وكالة التحول الرقمي). The agency oversees applications and platforms, data and analytics, digital infrastructure, and cybersecurity. It also needs a clear picture of projects belonging to the Strategy Agency and the Institutional Excellence Agency, because many digital initiatives depend on them. The absence of one tracking platform was the practical problem that this project addresses."
)
figure(
    "fig-org-structure.png",
    "Figure 1.1: Organizational structure of Hail Municipality — three agencies and nested departments used by the platform",
    width=6.4,
)

# Chapter 2
doc.add_heading("Chapter 2: Tasks and Experiences", level=1)
doc.add_heading("2.1 Tasks and Responsibilities", level=2)
body("During training at the Digital Transformation Agency, the trainee participated in the following tasks:")
numbered([
    "Observed how project status is currently collected from departments (meetings, messages, and spreadsheets).",
    "Helped follow up on digital initiatives and note which items were delayed or missing a clear completion date.",
    "Listed announced projects related to the three agencies for 2024–2026 as a working inventory.",
    "Identified the gap: follow-up is manual, slow, and without a unified progress percentage or evaluation.",
    "Defined the idea of an interactive tracking platform with a map, photos, and alerts.",
    "Analyzed users: a viewer who needs a live picture, and an administrator who updates records.",
    "Designed the system structure (agencies, departments, projects, images, updates, alerts).",
    "Implemented the public catalog, interactive map, project page, and alerts list.",
    "Implemented the admin panel to add, edit, and delete projects and upload photos.",
    "Tested filters, map pins, alert rules, and sample data, then published a GitHub Pages preview.",
])
doc.add_heading("2.2 Experiences", level=2)
numbered([
    "Understanding government workflow inside a municipal digital-transformation agency.",
    "Turning a real operational pain (manual follow-up) into system requirements and use cases.",
    "Designing a relational structure that matches the organization: agency → department → project.",
    "Building a bilingual RTL web interface with a map and status colors.",
    "Writing alert rules that convert dates and progress into follow-up signals.",
    "Using PHP and MySQL to store projects, photos, and history of updates.",
    "Preparing a shareable preview on GitHub while keeping full control locally on PHP/MySQL.",
])

# Chapter 3
doc.add_heading("Chapter 3: The Coop Project", level=1)
doc.add_heading("3.1 Introduction", level=2)
body(
    "Digital transformation is not only launching new applications. It also requires seeing whether those applications, infrastructure works, strategy programs, and excellence initiatives are moving on time. In the Digital Transformation Agency, project follow-up was not digital in a governed way. Each office kept its own picture. Managers asked for an update, staff gathered numbers by hand, and the answer arrived late. There was no common status list, no percentage that everyone used, and no map showing where work is happening in the city."
)
doc.add_heading("3.1.1 Problem Statement", level=3)
body("The core problem observed during training can be stated as follows:")
bullets([
    "There is no digital transformation of project follow-up itself; tracking is still manual.",
    "Follow-up is slow: status is requested through people, not through one platform.",
    "There is no clear evaluation: progress percentage, status, and expected date are not shown together.",
    "Projects that need a decision (late, on hold, or slipping) are not separated automatically.",
    "Photos, location, and history are not stored in one record, so field evidence is weak.",
    "Three agencies work in parallel, so a manager cannot see the whole region in one view.",
])
doc.add_heading("3.1.2 Problem Solution", level=3)
body(
    "The solution is an interactive Government Projects Tracking Platform for Hail Municipality. All announced projects of the three agencies (2024–2026) are stored in one database. Any viewer opens a map and a catalog. Each project shows progress percentage, status, expected date, neighborhood, photos, and alerts when follow-up is required. An administrator in the Digital Transformation Agency updates the record instead of sending a scattered file."
)

doc.add_heading("3.2 The Main Objectives", level=2)
bullets([
    "Replace manual, slow follow-up with a governed digital record.",
    "Show every project’s progress percentage, status, and expected date in one place.",
    "Place projects on an interactive map of Hail.",
    "Attach photos as visual evidence of scope and site.",
    "Alert staff when a project is overdue, delayed, on hold, or slower than elapsed time.",
    "Allow the agency administrator to add and update projects without a developer.",
    "Reflect the real organization: three agencies and nested departments.",
])

doc.add_heading("3.3 Main Users", level=2)
table(
    ["User", "Who", "Main goal"],
    [
        ["Viewer (staff / leadership)", "Employee in any of the three agencies, or a manager who needs a live picture", "See projects, map, percentages, and alerts without asking each office"],
        ["Administrator", "Authorized user in the Digital Transformation Agency", "Add projects, update progress, upload photos, manage departments"],
        ["System", "Alert engine and database", "Calculate delay and store history"],
    ],
)
p("Table 3.1: System users and responsibilities", center=True, size=11)

doc.add_heading("3.4 System Scope", level=2)
p("In scope", bold=True)
bullets([
    "Public catalog of projects for 2024, 2025, and 2026.",
    "Filters: year, agency, department, status, text search.",
    "Interactive Leaflet map with colored pins and popups.",
    "Project page: gallery, facts, description, update history, related projects.",
    "Alerts page for records that need follow-up.",
    "Organization page for agencies and departments.",
    "Admin login, dashboard, project form, photo upload, department management.",
])
p("Out of scope", bold=True)
bullets([
    "Citizen reporting from outside the municipality.",
    "Financial payment or procurement systems.",
    "Automatic integration with Balady or national platforms (left as future work).",
    "Full role hierarchy beyond one administrator role in this training version.",
])

doc.add_heading("3.5 System Software", level=2)
table(
    ["Layer", "Technology", "Role"],
    [
        ["Interface", "HTML5, CSS3, JavaScript", "RTL pages, filters, gallery, map interaction"],
        ["Map", "Leaflet 1.9", "Interactive city map and project pins"],
        ["Server", "PHP 8", "Pages, sessions, CSRF, file upload, alert rules"],
        ["Database", "MySQL / MariaDB", "Agencies, departments, projects, images, updates"],
        ["Local run", "XAMPP", "Apache/PHP and MySQL on the training machine"],
        ["Preview", "GitHub Pages", "Static copy of the public interface for sharing"],
    ],
)
p("Table 3.2: Software stack used in the project", center=True, size=11)

doc.add_heading("3.6 Timeline", level=2)
table(
    ["Phase", "Work"],
    [
        ["Week 1–2", "Observe agency follow-up, collect the problem, list projects and agencies"],
        ["Week 3", "Requirements, users, use cases, and system structure"],
        ["Week 4", "Database design and interface wire direction (map first, then cards)"],
        ["Week 5–6", "Implementation: public pages, map, alerts, admin CRUD, photos"],
        ["Week 7", "Testing (filters, alerts, add/delete project) and GitHub preview"],
        ["Week 8", "Final report: structure, use cases, and conclusions"],
    ],
)

doc.add_heading("3.7 System Development Methodology", level=2)
body(
    "The project used the Waterfall model because the problem and the organization were already known: three agencies, a need for a catalog, a map, and an admin. Requirements were written first, then structure and use cases, then the database, then coding, then testing. This matches government training work where the outcome must be documented and traceable."
)
figure(
    "fig-waterfall.png",
    "Figure 3.1: Waterfall methodology applied to the Government Projects Tracking Platform",
    width=6.2,
)

doc.add_heading("3.7.1 Functional Requirements", level=3)
table(
    ["ID", "Requirement"],
    [
        ["FR-01", "The viewer shall browse all projects grouped by agency."],
        ["FR-02", "The viewer shall filter by year, agency, department, status, and search text."],
        ["FR-03", "The viewer shall see an interactive map with a pin per project."],
        ["FR-04", "Each pin and card shall show progress percentage and status."],
        ["FR-05", "The viewer shall open a project page with photos, expected date, and description."],
        ["FR-06", "The system shall list alerts for projects that need follow-up."],
        ["FR-07", "The administrator shall log in with a protected password."],
        ["FR-08", "The administrator shall add, edit, and delete projects."],
        ["FR-09", "The administrator shall upload photos and choose a cover image."],
        ["FR-10", "The administrator shall update progress and a follow-up note."],
        ["FR-11", "The administrator shall manage departments under agencies."],
        ["FR-12", "The system shall keep a history of progress updates."],
    ],
)
p("Table 3.3: Functional requirements", center=True, size=11)

doc.add_heading("3.7.2 Non-Functional Requirements", level=3)
bullets([
    "Arabic RTL interface with a clear visual identity (platform logo).",
    "Response time suitable for a local or small hosting environment.",
    "Password hashing (bcrypt) and CSRF tokens on admin forms.",
    "Works on current Chrome, Edge, and Firefox.",
    "Map remains usable when JavaScript is limited (project list still visible).",
    "Alert rules must be explainable (overdue date, delayed status, on hold, slow progress).",
])

doc.add_heading("3.8 System Structure", level=2)
body(
    "The structure follows the real organization of Hail Municipality rather than a flat list of projects. This is the backbone of the platform."
)
p("Organizational structure", bold=True)
bullets([
    "Hail Municipality",
    "Agency of Digital Transformation → departments: applications, data, infrastructure, cybersecurity.",
    "Agency of Strategy → departments: planning, performance, studies, partnerships.",
    "Agency of Institutional Excellence → departments: quality, development, beneficiary experience, innovation.",
    "Each department owns many projects. Each project has images and progress updates.",
])
figure(
    "fig-org-structure.png",
    "Figure 3.2: Organizational structure implemented in the platform (Municipality → Agencies → Departments → Projects)",
    width=6.4,
)
p("Software structure", bold=True)
bullets([
    "Presentation: index, project, alerts, structure, admin pages (HTML/CSS/JS).",
    "Application: PHP includes (bootstrap, layout, alert rules, upload).",
    "Data: MySQL tables with foreign keys from agency to department to project.",
    "Integration: Leaflet map reading project coordinates from the server.",
])
figure(
    "fig-architecture.png",
    "Figure 3.3: Layered software architecture (presentation, application, data, and map integration)",
    width=6.3,
)
p("Alert structure (business rules)", bold=True)
bullets([
    "Overdue: expected date has passed and the project is not completed.",
    "Delayed or on hold: status itself requires a decision.",
    "Needs follow-up: status set by the agency.",
    "Progress lag: elapsed time is far ahead of the recorded percentage.",
    "Critical priority or a written follow-up note.",
])

doc.add_heading("3.9 Use Cases", level=2)
body(
    "Use cases are the center of this report. They describe what each user can do with the platform, in the language of the Digital Transformation Agency, not only as screens."
)
table(
    ["ID", "Use case", "Actor", "Goal"],
    [
        ["UC-01", "Browse project catalog", "Viewer", "See all projects by agency"],
        ["UC-02", "Filter and search", "Viewer", "Narrow the list by year, status, or name"],
        ["UC-03", "View interactive map", "Viewer", "Locate projects in Hail"],
        ["UC-04", "View project details", "Viewer", "Read percentage, status, date, photos"],
        ["UC-05", "View follow-up alerts", "Viewer", "Know which projects need a decision"],
        ["UC-06", "View agencies and departments", "Viewer", "Understand who owns which work"],
        ["UC-07", "Log in / log out", "Administrator", "Open the control panel securely"],
        ["UC-08", "Add / edit / delete project", "Administrator", "Keep the record governed"],
        ["UC-09", "Upload photos and set cover", "Administrator", "Attach visual evidence"],
        ["UC-10", "Update progress and note", "Administrator", "Replace a verbal update with a stored percentage"],
        ["UC-11", "Manage departments", "Administrator", "Keep the structure aligned with the agency"],
        ["UC-12", "View admin dashboard", "Administrator", "See counts, averages, and latest alerts"],
    ],
)
p("Table 3.4: Use-case catalog", center=True, size=11)
body(
    "The UML use case diagram below follows the same idea as standard software-engineering reports: two stick-figure actors, a system boundary, ovals for each use case, and include/extend relationships. The Viewer stays on the left (read-only catalog, map, alerts, and structure). The Administrator stays on the right (login, dashboard, CRUD, photos, progress, departments). Compute alerts sits in the middle because it is derived by the system from stored dates and percentages."
)
figure(
    "fig-usecase.png",
    "Figure 3.4: Use case diagram of the Government Projects Tracking Platform",
    width=6.5,
)

doc.add_heading("3.9.1 Actors and system boundary", level=3)
body(
    "Outside the boundary: national platforms (Balady), paper memos, and informal WhatsApp groups. Inside the boundary: the tracking website and its database. The Viewer never writes data. The Administrator is the only writer. The System actor calculates alerts whenever a page is loaded, using stored dates and percentages; nobody ticks a separate “send alert” button."
)

doc.add_heading("3.9.2 UC-01 Browse project catalog", level=3)
p("Actor: Viewer.  Precondition: the database has seed or live projects.")
p("Main flow", bold=True)
numbered([
    "The viewer opens the home page.",
    "The system loads agencies, departments, and projects for 2024–2026.",
    "The system shows the map, a short alert panel, KPI numbers, then cards grouped by agency.",
    "Each card shows cover photo, status, progress bar, neighborhood, and schedule label.",
    "The viewer may open a card to start UC-04.",
])
p("Alternative: if no project matches a filter, an empty message is shown instead of a false zero map.")

doc.add_heading("3.9.3 UC-03 View interactive map", level=3)
table(
    ["Field", "Description"],
    [
        ["Name", "View interactive map"],
        ["Actor", "Viewer"],
        ["Precondition", "Projects have latitude and longitude"],
        ["Trigger", "Opening the home page or choosing Map"],
        ["Main success", "Pins appear; color matches status; number is progress %"],
        ["Postcondition", "Viewer understands where work is concentrated in Hail"],
    ],
)
p("Table 3.5: UC-03 specification", center=True, size=11)
p("Main flow", bold=True)
numbered([
    "The system reads coordinates, status, progress, and alert flag.",
    "Leaflet draws the city map and a pin for each project.",
    "Green-family / navy / red / brown pins distinguish completed, in progress, follow-up, delayed, on hold, and planned.",
    "The viewer clicks a pin and reads a popup: title, agency, status, percentage, expected date.",
    "The viewer may open full details or press “show on map” from a card to focus that pin.",
])
p("This use case solves the old problem of follow-up without geography: a delayed fiber project in Al-Musif is no longer only a line in a sheet.")

doc.add_heading("3.9.4 UC-04 View project details", level=3)
table(
    ["Field", "Description"],
    [
        ["Name", "View project details"],
        ["Actor", "Viewer"],
        ["Data shown", "Code, agency, department, status, progress ring, expected date, manager, budget, location, photos, description, update history, alerts"],
        ["Postcondition", "Viewer can evaluate the project without calling the owner office"],
    ],
)
p("Table 3.6: UC-04 specification", center=True, size=11)
numbered([
    "The viewer selects a project from the catalog, map, or alerts.",
    "The system loads the project, images, updates, and related projects in the same department.",
    "If alert rules match, a banner lists why follow-up is needed (overdue, delayed, note, and so on).",
    "The viewer switches photos in the gallery.",
    "The viewer may jump to a related project or return to the catalog.",
])

doc.add_heading("3.9.5 UC-05 View follow-up alerts", level=3)
body(
    "This use case is the direct answer to “there is no evaluation.” The system does not wait for someone to remember a late project. It derives the need for follow-up from data."
)
table(
    ["Rule", "Meaning for the agency"],
    [
        ["Expected date passed and not completed", "The promise to finish was broken"],
        ["Status = delayed", "The agency already classified delay"],
        ["Status = on hold", "Work stopped; a resume decision is required"],
        ["Status = needs follow-up", "Someone already flagged the file"],
        ["Progress much lower than elapsed time", "The percentage is not honest versus the calendar"],
        ["Priority = critical", "Leadership asked for extra attention"],
        ["Follow-up note exists", "A written operational remark is still open"],
    ],
)
p("Table 3.7: Alert rules used in UC-05", center=True, size=11)

doc.add_heading("3.9.6 UC-08 Add, edit, or delete a project", level=3)
table(
    ["Field", "Description"],
    [
        ["Actor", "Administrator (Digital Transformation Agency)"],
        ["Precondition", "Valid login session"],
        ["Main success", "The catalog, map, and alerts change immediately"],
        ["Postcondition", "A history row is stored when progress changes"],
    ],
)
p("Table 3.8: UC-08 specification", center=True, size=11)
numbered([
    "The administrator logs in (UC-07).",
    "The administrator opens Add project or Edit.",
    "The form captures: department, title, summary, description, status, progress (0–100), announced year, start date, expected date, location name, coordinates, budget, manager, priority, follow-up note.",
    "The administrator may attach photos and mark one as cover (UC-09).",
    "The system validates required fields and CSRF token, then saves.",
    "If progress changed, the system inserts a row in project_updates.",
    "The public pages now show the new percentage and, if rules match, an alert.",
])
p("Exception: deleting a project removes its images and updates (cascade), so the map never keeps an orphan pin.")

doc.add_heading("3.9.7 UC-10 Update progress and follow-up note", level=3)
body(
    "Before the system, an update was a spoken sentence in a meeting. This use case turns that sentence into a number and a stored note. Example: progress moves from 41% to 50% for the cybersecurity operations center, with a note that night shifts are still incomplete. The alert remains until the underlying rule is cleared (date, status, or note)."
)

doc.add_heading("3.9.8 Use-case relationships", level=3)
bullets([
    "UC-02 includes UC-01 (filtering is a variation of browsing).",
    "UC-03 and UC-04 extend UC-01 (map and details start from the catalog).",
    "UC-05 uses the same project records as UC-01; it only applies alert rules.",
    "UC-08 includes UC-09 and UC-10 when the administrator saves photos or a new percentage.",
    "UC-12 includes UC-05 as a short list of the most urgent alerts.",
])

doc.add_heading("3.10 Sequence, Class, and Database", level=2)
doc.add_heading("3.10.1 Sequence: viewer opens a late project from the map", level=3)
numbered([
    "Viewer → Browser: open home page.",
    "Browser → PHP: request index.php.",
    "PHP → MySQL: fetch projects, agencies, images (cover), compute alerts.",
    "PHP → Browser: HTML plus JavaScript array of coordinates.",
    "Browser → Leaflet: draw pins.",
    "Viewer → Pin: click a red follow-up pin.",
    "Browser → Viewer: popup with percentage and expected date.",
    "Viewer → Browser: open details.",
    "PHP → MySQL: fetch project, gallery, updates.",
    "PHP → Viewer: page with photos, ring, and alert banner.",
])
figure(
    "fig-sequence-viewer.png",
    "Figure 3.5: Sequence diagram — viewer opens a late project from the interactive map",
    width=6.5,
)
doc.add_heading("3.10.2 Sequence: administrator updates percentage", level=3)
numbered([
    "Administrator → login form: username and password.",
    "PHP → users table: verify bcrypt hash, start session.",
    "Administrator → project form: new progress and follow-up note.",
    "PHP: validate CSRF and fields.",
    "PHP → projects: UPDATE progress, status, dates, note.",
    "PHP → project_updates: INSERT history row.",
    "PHP → optional project_images: store uploads.",
    "Next viewer request reads the new percentage and may see a new alert.",
])
figure(
    "fig-sequence-admin.png",
    "Figure 3.6: Sequence diagram — administrator updates progress and follow-up note",
    width=6.5,
)
doc.add_heading("3.10.3 Main classes / modules", level=3)
table(
    ["Module", "Responsibility"],
    [
        ["bootstrap.php", "Config, PDO, filters, CRUD helpers, alert rules, uploads"],
        ["layout.php", "Header with logo, navigation, admin shell, footer"],
        ["index.php", "Catalog, KPIs, map data, agency grouping"],
        ["project.php", "Details, gallery, facts, related projects"],
        ["alerts.php", "List of projects that need follow-up"],
        ["structure.php", "Agencies and nested departments"],
        ["admin/*", "Login, dashboard, project form, departments"],
        ["app.js", "Map pins, popups, gallery thumbs, mobile menu"],
    ],
)
figure(
    "fig-class.png",
    "Figure 3.7: Class / module diagram of the tracking platform",
    width=6.4,
)
doc.add_heading("3.10.4 Database design", level=3)
body("The schema is relational and matches the municipality structure.")
table(
    ["Table", "Purpose"],
    [
        ["users", "Administrator accounts (bcrypt password)"],
        ["agencies", "The three agencies and brand color"],
        ["departments", "Nested offices under each agency"],
        ["projects", "The tracking record: status, progress, dates, coordinates, note"],
        ["project_images", "Photos and cover flag"],
        ["project_updates", "History of percentage changes"],
    ],
)
p("Table 3.9: Database tables", center=True, size=11)
table(
    ["Field", "Meaning for follow-up"],
    [
        ["progress", "Clear evaluation from 0 to 100"],
        ["status", "planned / in_progress / needs_followup / delayed / on_hold / completed"],
        ["expected_date", "Used to detect overdue work"],
        ["latitude, longitude", "Map position in Hail"],
        ["follow_note", "Open operational remark"],
        ["priority", "normal path versus critical attention"],
        ["announced_year", "2024, 2025, or 2026"],
    ],
)
p("Table 3.10: Key fields in projects", center=True, size=11)
body("Relationships: agency 1–N departments; department 1–N projects; project 1–N images; project 1–N updates. Deleting a project removes its images and updates.")
figure(
    "fig-er.png",
    "Figure 3.8: Entity–relationship diagram of the tracking database",
    width=6.5,
)

doc.add_heading("3.11 Interface Design", level=2)
body(
    "The interface is Arabic RTL. The platform logo sits in the dark header. Screens below are real captures of the running system (PHP + SQLite/MySQL demo data), not mock drawings. They show how the structure and the use cases appear to the Viewer and to the Administrator."
)

doc.add_heading("3.11.1 Home page: map, alerts, and evaluation numbers", level=3)
body(
    "This is the first screen a manager sees. On the right is the interactive Hail map: each pin is a project, the number is the progress percentage, and the color is the status (completed, in progress, needs follow-up, delayed, on hold, or planned). On the left is a live list of the most urgent alerts, so delay is visible before scrolling. Under the map, four KPI cards give a one-look evaluation: 26 projects in the demo, 58% average progress, 9 records that need follow-up, and 7 completed. Year chips (2024 / 2025 / 2026) and filters for agency, status, and search sit under the numbers. This screen implements UC-01, UC-02, UC-03, and part of UC-05."
)
figure(
    "ui-home-map.png",
    "Figure 3.9: Home page — interactive map of Hail, current alerts, and KPI evaluation cards",
    width=6.4,
)

doc.add_heading("3.11.2 Home page: project catalog by agency", level=3)
body(
    "Scrolling the same page shows the catalog. Projects are not a flat list: they are grouped under the Digital Transformation Agency, then Strategy, then Institutional Excellence. Each card has a cover photo, status pill, progress bar, neighborhood, remaining days, and a link to focus the pin on the map. Department chips under the agency heading let the viewer narrow the view without leaving the structure of the municipality. This is the visual answer to the training problem: every project has a photo, a percentage, and an owner office."
)
figure(
    "ui-home-catalog.png",
    "Figure 3.10: Catalog cards grouped by agency, with photos, status, and progress bars",
    width=6.4,
)

doc.add_heading("3.11.3 Project details", level=3)
body(
    "Opening a card (example: Open Data Platform, code HL-2025-006) shows the evaluation that was missing in the manual workflow. The page states the agency and department, a delayed status, a progress ring (34%), announced year, priority, and start date. A red banner lists why follow-up is required: delayed status, overdue expected date, and a stored follow-up note. The photo gallery is on the same screen so the file is not only numbers. This screen is UC-04 plus the alert rules of UC-05 applied to one record."
)
figure(
    "ui-project.png",
    "Figure 3.11: Project details — progress ring, facts, photo, and follow-up banner",
    width=6.4,
)

doc.add_heading("3.11.4 Follow-up alerts", level=3)
body(
    "The alerts page lists only projects that broke a rule: overdue date, delayed or on-hold status, slow progress versus elapsed time, critical priority, or an open follow-up note. Each row shows a thumbnail, the reasons in Arabic, the percentage, the neighborhood, and how many days the record is late. In the seed data nine projects appear. Leadership can open this page instead of collecting WhatsApp updates. This is UC-05."
)
figure(
    "ui-alerts.png",
    "Figure 3.12: Alerts page — projects that need a decision, with reasons and percentage",
    width=6.4,
)

doc.add_heading("3.11.5 Agencies and departments", level=3)
body(
    "The structure screen is the organizational chart as a working interface. Three cards represent the three agencies. Each card lists nested departments, the number of projects, and the average progress of that agency. A button opens the catalog filtered to that agency. This screen is UC-06 and it keeps the platform aligned with how Hail Municipality is actually organized."
)
figure(
    "ui-structure.png",
    "Figure 3.13: Agencies and departments screen — Digital Transformation, Strategy, and Institutional Excellence",
    width=6.4,
)

doc.add_heading("3.11.6 Administrator login", level=3)
body(
    "Writing data is not public. The login card uses the platform logo, username, password, CSRF protection, and bcrypt verification. Only after a valid session can staff add a project or change a percentage. This is UC-07. The Viewer path never shows these fields."
)
figure(
    "ui-login.png",
    "Figure 3.14: Administrator login screen",
    width=6.2,
)

doc.add_heading("3.11.7 Admin dashboard", level=3)
body(
    "After login, the navy sidebar (overview, projects, add project, departments) marks the admin area. The overview repeats the same evaluation numbers (26 / 58% / 9 alerts / 7 completed), shows average progress per agency as bars, and lists the latest progress updates. This is UC-12: a staff view of the same truth the public catalog uses."
)
figure(
    "ui-admin-dashboard.png",
    "Figure 3.15: Admin dashboard — counts, agency bars, and latest updates",
    width=6.4,
)

doc.add_heading("3.11.8 Admin project list and edit form", level=3)
body(
    "The projects table is the governed register: code, title, agency, year, percentage, status, expected date, and actions (view / edit / delete). Filters match the public catalog so staff search the same way. Adding or editing a project (UC-08, UC-09, UC-10) uses one form: title, department, summary, description, status, priority, progress slider (0–100), announced year, dates, location, and follow-up note. Saving updates the map, the catalog, and the alert list immediately. The screenshot below is the Open Data Platform record being edited at 34% with status Delayed — the same values the Viewer sees on the details page."
)
figure(
    "ui-admin-projects.png",
    "Figure 3.16: Admin project list — governed register with edit and delete",
    width=6.4,
)
figure(
    "ui-admin-form.png",
    "Figure 3.17: Admin form — update title, department, status, progress percentage, and dates",
    width=6.4,
)
body(
    "Preview of the public screens: https://moneerafahaid-collab.github.io/government-projects-tracking/"
)
body(
    "Local run: start-server.bat or XAMPP, then install.php to create the MySQL schema. Demo administrator: admin / Admin@2026 (training only)."
)

doc.add_heading("3.12 Testing summary", level=2)
bullets([
    "Catalog loads 26 sample projects across three agencies.",
    "Year chips 2024 / 2025 / 2026 change counts correctly.",
    "Map pins open popups and match card locations.",
    "Alert list included overdue and on-hold records (nine alerts in the seed set).",
    "Admin can add a project and delete it; the map count follows.",
    "Photo upload accepts jpg/png/webp and sets a cover.",
    "GitHub Pages preview shows the public journey without the live admin database.",
])

# Chapter 4
doc.add_heading("Chapter 4: Recommendations and Conclusion", level=1)
doc.add_heading("4.1 Recommendations", level=2)
numbered([
    "Adopt the platform inside the Digital Transformation Agency as the official follow-up register, instead of parallel spreadsheets.",
    "Assign one data owner per department to update percentage and expected date weekly.",
    "Connect later with Balady or other national services for license-related projects (future work).",
    "Replace demonstration photos with real field photos after official approval.",
    "Add more roles (agency manager vs. data entry) when the municipality scales the system.",
    "Keep GitHub for source code, and host the live PHP system on the municipality’s internal server.",
])
doc.add_heading("4.2 Conclusion", level=2)
body(
    "Cooperative training at Hail Municipality’s Digital Transformation Agency showed a clear gap: the municipality talks about digital transformation, but project follow-up was still manual, slow, and without a shared percentage or evaluation. The Government Projects Tracking Platform answers that gap with a governed record, an interactive map, photos, expected dates, and automatic alerts. The structure mirrors the three agencies and their departments. The use cases separate viewing from administration, so leadership can see delay without waiting for a meeting, and the agency can update the truth in one form. The work is a complete training product: analysis, structure, use cases, database, implementation, and a public preview. It is a foundation for fuller digital follow-up, not a replacement for every municipal system."
)

doc.add_heading("References", level=1)
numbered([
    "Kingdom of Saudi Arabia, Vision 2030.",
    "Hail Municipality (Amanat Hail), official portal and municipal service directions.",
    "Digital Government Authority, digital platform quality directions for government websites.",
    "Leaflet documentation, interactive maps for the web.",
    "PHP Manual, PDO and password hashing.",
    "University of Hail, College of Computer Science and Engineering, cooperative training report guidelines (structure used in this document).",
])

ALT = OUT_DIR / "Final_Report_Aseel_Alrashidi_202308711_with_diagrams.docx"
try:
    doc.save(ALT)
    print("saved", ALT)
except PermissionError:
    alt2 = OUT_DIR / "Final_Report_Aseel_Alrashidi_202308711_screens.docx"
    doc.save(alt2)
    print("locked diagrams file, saved", alt2)
try:
    doc.save(OUT)
    print("saved", OUT)
except PermissionError:
    print("original docx still open, skipped")
