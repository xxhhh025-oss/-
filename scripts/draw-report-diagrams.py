# -*- coding: utf-8 -*-
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse, Circle, Rectangle, FancyArrow
import numpy as np

OUT = Path(r"c:\Users\a\OneDrive\Desktop\الطلاب\اسيل مبروك الرشيدي 202308711\التقرير النهائي\figures")
OUT.mkdir(parents=True, exist_ok=True)

NAVY = "#0B1F2A"
TEAL = "#1d4e6e"
COPPER = "#C4843C"
GREEN = "#2F6F5E"
PURPLE = "#5b4b8a"
GOLD = "#b08d3e"
BG = "#ffffff"
BOX_C = dict(boxstyle="round,pad=0.35,rounding_size=0.18", facecolor="#eef6fb", edgecolor=TEAL, linewidth=1.6)


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", name)


def title(ax, text):
    ax.set_title(text, fontsize=14, fontweight="bold", color=NAVY, pad=12)


def stick(ax, x, y, label, color, scale=1.0):
    r = 0.22 * scale
    ax.add_patch(Circle((x, y + 0.85 * scale), r, fill=False, edgecolor=color, linewidth=2.2, zorder=5))
    ax.plot([x, x], [y + 0.63 * scale, y + 0.12 * scale], color=color, lw=2.2, zorder=5)
    ax.plot([x - 0.32 * scale, x + 0.32 * scale], [y + 0.48 * scale, y + 0.48 * scale], color=color, lw=2.2, zorder=5)
    ax.plot([x, x - 0.28 * scale], [y + 0.12 * scale, y - 0.35 * scale], color=color, lw=2.2, zorder=5)
    ax.plot([x, x + 0.28 * scale], [y + 0.12 * scale, y - 0.35 * scale], color=color, lw=2.2, zorder=5)
    ax.text(x, y - 0.58 * scale, label, ha="center", va="top", fontsize=8.5, color=color, fontweight="bold")


def oval(ax, x, y, w, h, text, fc, ec):
    e = Ellipse((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=3)
    ax.add_patch(e)
    ax.text(x, y, text, ha="center", va="center", fontsize=7.2, color=NAVY, zorder=4, wrap=True)


def rbox(ax, x, y, w, h, text, fc, ec, fs=8, tw=True):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                       facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=3)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color="white" if tw else NAVY,
            fontweight="bold", zorder=4)


def arrow(ax, a, b, color=NAVY, rad=0):
    ax.annotate("", xy=b, xytext=a,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.3, connectionstyle=f"arc3,rad={rad}"))


# ---------- 1 org structure ----------
fig, ax = plt.subplots(figsize=(11.2, 7.2))
ax.set_xlim(0, 12)
ax.set_ylim(0, 8)
ax.axis("off")
title(ax, "Organizational Structure — Hail Municipality")
rbox(ax, 3.7, 7.05, 4.6, 0.7, "Hail Municipality (Amanat Hail)", NAVY, NAVY, 10)
# agencies
ag = [
    (0.3, 5.55, 3.5, "#163445", "Digital Transformation\nAgency"),
    (4.25, 5.55, 3.5, COPPER, "Strategy Agency"),
    (8.2, 5.55, 3.5, GREEN, "Institutional Excellence\nAgency"),
]
for x, y, w, c, t in ag:
    rbox(ax, x, y, w, 0.95, t, c, c, 8.5)
    ax.plot([6, x + w / 2], [7.05, y + 0.95], color=NAVY, lw=1.2)
depts = [
    (0.25, ["Applications &\nPlatforms", "Data &\nAnalytics", "Digital\nInfrastructure", "Cybersecurity"]),
    (4.2, ["Strategic\nPlanning", "Performance &\nFollow-up", "Studies &\nDecision Support", "Partnerships &\nInvestment"]),
    (8.15, ["Quality &\nExcellence", "Institutional\nDevelopment", "Beneficiary\nExperience", "Innovation &\nImprovement"]),
]
for base, names in depts:
    for i, n in enumerate(names):
        x = base + (i % 2) * 1.75
        y = 3.55 - (i // 2) * 1.35
        rbox(ax, x, y, 1.65, 1.05, n, "#f4efe6", TEAL, 6.6, tw=False)
        ax.plot([base + 1.75, x + 0.82], [5.55, y + 1.05], color="#8aa", lw=0.9)
rbox(ax, 3.5, 0.25, 5.0, 0.7, "Each department owns multiple tracked projects", "#fff", COPPER, 8, tw=False)
save(fig, "fig-org-structure.png")

# ---------- 2 architecture ----------
fig, ax = plt.subplots(figsize=(11.2, 5.6))
ax.set_xlim(0, 12)
ax.set_ylim(0, 6.2)
ax.axis("off")
title(ax, "System Architecture — Government Projects Tracking")
layers = [
    (0.3, "Presentation\nLayer", "#1d4e6e", "Browser (RTL UI)\nHTML / CSS / JS\nLeaflet Map\nProject cards\nAlert list"),
    (3.25, "Application\nLayer", "#2F6F5E", "PHP 8 pages\nSessions / CSRF\nAlert rules\nUpload handler\nAdmin CRUD"),
    (6.2, "Data Access\nLayer", "#C4843C", "PDO prepared\nqueries\nCover image\nlookup\nFilters"),
    (9.15, "Database\nLayer", "#0B1F2A", "MySQL\nusers\nagencies\ndepartments\nprojects\nimages / updates"),
]
for x, head, c, body in layers:
    rbox(ax, x, 4.55, 2.55, 1.15, head, c, c, 9)
    rbox(ax, x, 1.55, 2.55, 2.8, body, "#f7fafc", c, 8, tw=False)
for x in [2.85, 5.8, 8.75]:
    arrow(ax, (x, 3.0), (x + 0.4, 3.0), TEAL)
ax.text(6, 0.55, "Viewer and Administrator use the same database; only Administrator writes records.",
        ha="center", fontsize=8, color=NAVY)
save(fig, "fig-architecture.png")

# ---------- 3 waterfall ----------
fig, ax = plt.subplots(figsize=(10.5, 3.4))
ax.set_xlim(0, 11)
ax.set_ylim(0, 3.2)
ax.axis("off")
title(ax, "Development Methodology — Waterfall")
steps = ["Requirements", "Design\n(Use cases &\nstructure)", "Implementation", "Testing", "Deployment\n& Report"]
for i, s in enumerate(steps):
    x = 0.35 + i * 2.15
    rbox(ax, x, 0.85, 1.9, 1.35, s, TEAL if i % 2 == 0 else COPPER, NAVY, 8)
    if i < 4:
        arrow(ax, (x + 1.9, 1.5), (x + 2.15, 1.5), NAVY)
save(fig, "fig-waterfall.png")

# ---------- 4 USE CASE (main request) ----------
fig, ax = plt.subplots(figsize=(12.2, 8.4))
ax.set_xlim(-0.2, 12.4)
ax.set_ylim(-0.4, 8.6)
ax.axis("off")
title(ax, "Use Case Diagram — Government Projects Tracking Platform")
# system boundary
border = FancyBboxPatch((1.55, 0.15), 9.0, 7.55, boxstyle="round,pad=0.08,rounding_size=0.2",
                        facecolor="#fbfaf6", edgecolor=NAVY, linewidth=1.8)
ax.add_patch(border)
ax.text(6.05, 7.45, "Government Projects Tracking Platform", ha="center", fontsize=9, fontweight="bold", color=NAVY)

stick(ax, 0.55, 3.6, "Viewer\n(Agency staff /\nLeadership)", TEAL, 1.05)
stick(ax, 11.65, 3.6, "Administrator\n(Digital Transf.\nAgency)", COPPER, 1.05)

# viewer ovals
v_cases = [
    (3.35, 6.55, "Browse catalog"),
    (3.35, 5.55, "Filter / search"),
    (3.35, 4.55, "View interactive map"),
    (3.35, 3.55, "View project details"),
    (3.35, 2.55, "View follow-up alerts"),
    (3.35, 1.55, "View agencies &\ndepartments"),
]
for x, y, t in v_cases:
    oval(ax, x, y, 2.55, 0.78, t, "#d7ecf8", TEAL)
    arrow(ax, (1.05, 3.85), (x - 1.28, y), TEAL, rad=0.08 if y > 4 else -0.05)

# admin ovals
a_cases = [
    (8.7, 6.55, "Log in / log out"),
    (8.7, 5.55, "View dashboard"),
    (8.7, 4.55, "Add / edit / delete\nproject"),
    (8.7, 3.45, "Upload photos &\nset cover"),
    (8.7, 2.35, "Update progress\n& follow-up note"),
    (8.7, 1.25, "Manage departments"),
]
for x, y, t in a_cases:
    oval(ax, x, y, 2.7, 0.82, t, "#f8e6c8", COPPER)
    arrow(ax, (11.15, 3.85), (x + 1.35, y), COPPER, rad=-0.08 if y > 4 else 0.05)

# include relations
oval(ax, 6.05, 4.55, 2.35, 0.72, "Compute alerts", "#fde8e8", "#B42318")
ax.annotate("", xy=(4.85, 4.55), xytext=(3.35 + 1.25, 2.55),
            arrowprops=dict(arrowstyle="-|>", color="#B42318", lw=1.1, ls="--"))
ax.text(5.15, 3.35, "<<include>>", fontsize=7, color="#B42318", rotation=40)
ax.annotate("", xy=(7.2, 4.55), xytext=(8.7 - 1.35, 2.35),
            arrowprops=dict(arrowstyle="-|>", color="#B42318", lw=1.1, ls="--"))
ax.text(7.55, 3.2, "<<include>>", fontsize=7, color="#B42318")
ax.annotate("", xy=(3.35, 5.15), xytext=(3.35, 5.95),
            arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.1, ls="--"))
ax.text(3.55, 5.28, "<<include>>", fontsize=6.5, color=GREEN)
ax.annotate("", xy=(3.35, 4.95), xytext=(3.35, 4.15),
            arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=1.1, ls="--"))
ax.text(3.55, 4.25, "<<extend>>", fontsize=6.5, color=PURPLE)
save(fig, "fig-usecase.png")

# ---------- 5 sequence viewer ----------
fig, ax = plt.subplots(figsize=(11.4, 7.0))
ax.set_xlim(0, 12)
ax.set_ylim(0, 8)
ax.axis("off")
title(ax, "Sequence Diagram — Viewer locates a delayed project")
actors = [("Viewer", 1.5), ("Browser", 4.3), ("PHP App", 7.2), ("MySQL", 10.2)]
for name, x in actors:
    rbox(ax, x - 0.95, 7.15, 1.9, 0.55, name, TEAL, TEAL, 8)
    ax.plot([x, x], [7.15, 0.5], color="#bbb", lw=1.2, ls="--")
msgs = [
    (1.5, 4.3, 6.55, "1. Open home page"),
    (4.3, 7.2, 5.95, "2. GET index.php"),
    (7.2, 10.2, 5.35, "3. Fetch projects +\n   covers"),
    (10.2, 7.2, 4.75, "4. Rows + alerts"),
    (7.2, 4.3, 4.15, "5. HTML + map JSON"),
    (4.3, 1.5, 3.55, "6. Draw pins"),
    (1.5, 4.3, 2.95, "7. Click delayed pin"),
    (4.3, 7.2, 2.35, "8. GET project.php"),
    (7.2, 10.2, 1.75, "9. Project, photos,\n    updates"),
    (7.2, 1.5, 1.05, "10. Details + alert banner"),
]
for x1, x2, y, lab in msgs:
    ax.annotate("", xy=(x2, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.15))
    mx = (x1 + x2) / 2
    ax.text(mx, y + 0.08, lab, ha="center", va="bottom", fontsize=6.6, color=NAVY)
save(fig, "fig-sequence-viewer.png")

# ---------- 6 sequence admin ----------
fig, ax = plt.subplots(figsize=(11.4, 6.6))
ax.set_xlim(0, 12)
ax.set_ylim(0, 7.4)
ax.axis("off")
title(ax, "Sequence Diagram — Administrator updates progress")
actors = [("Administrator", 1.5), ("Admin UI", 4.4), ("PHP App", 7.3), ("MySQL", 10.2)]
for name, x in actors:
    rbox(ax, x - 1.05, 6.6, 2.1, 0.55, name, COPPER, COPPER, 8)
    ax.plot([x, x], [6.6, 0.45], color="#ccc", lw=1.2, ls="--")
msgs = [
    (1.5, 4.4, 6.05, "1. Submit login"),
    (4.4, 7.3, 5.5, "2. Verify bcrypt"),
    (7.3, 10.2, 4.95, "3. SELECT user"),
    (10.2, 1.5, 4.4, "4. Session + dashboard"),
    (1.5, 4.4, 3.85, "5. Save new progress %"),
    (4.4, 7.3, 3.3, "6. CSRF + validate"),
    (7.3, 10.2, 2.75, "7. UPDATE projects"),
    (7.3, 10.2, 2.15, "8. INSERT project_updates"),
    (10.2, 1.5, 1.5, "9. Catalog/map/alerts refreshed"),
]
for x1, x2, y, lab in msgs:
    ax.annotate("", xy=(x2, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="-|>", color=COPPER, lw=1.15))
    ax.text((x1 + x2) / 2, y + 0.07, lab, ha="center", va="bottom", fontsize=6.7, color=NAVY)
save(fig, "fig-sequence-admin.png")

# ---------- 7 class ----------
fig, ax = plt.subplots(figsize=(11.4, 6.8))
ax.set_xlim(0, 12)
ax.set_ylim(0, 7.2)
ax.axis("off")
title(ax, "Class Diagram — Core Domain")


def clazz(x, y, w, h, head, lines, hc):
    rbox(ax, x, y + h - 0.45, w, 0.45, head, hc, hc, 8)
    body = FancyBboxPatch((x, y), w, h - 0.45, boxstyle="round,pad=0.01,rounding_size=0.05",
                          facecolor="white", edgecolor=hc, linewidth=1.4)
    ax.add_patch(body)
    ax.text(x + 0.12, y + h - 0.62, "\n".join(lines), ha="left", va="top", fontsize=6.6, color=NAVY, family="monospace")


clazz(0.25, 4.55, 2.7, 2.3, "Agency", ["id", "name", "slug", "color", "+departments()"], TEAL)
clazz(3.3, 4.35, 2.85, 2.5, "Department", ["id", "agency_id", "name", "+projects()"], GREEN)
clazz(6.5, 3.7, 3.15, 3.15, "Project", ["id", "code", "title", "status", "progress", "expected_date", "lat, lng", "follow_note", "+alerts()", "+cover()"], COPPER)
clazz(0.4, 0.7, 2.7, 2.35, "User", ["id", "username", "password_hash", "role", "+login()"], NAVY)
clazz(3.5, 0.55, 2.85, 2.5, "ProjectImage", ["id", "project_id", "file_path", "is_cover", "caption"], PURPLE)
clazz(6.7, 0.55, 2.85, 2.5, "ProjectUpdate", ["id", "project_id", "progress", "note", "created_at"], GOLD)
arrow(ax, (2.95, 5.6), (3.3, 5.6), NAVY)
ax.text(3.1, 5.72, "1", fontsize=7)
ax.text(3.15, 5.35, "*", fontsize=8)
arrow(ax, (6.15, 5.5), (6.5, 5.5), NAVY)
ax.text(6.25, 5.62, "1")
ax.text(6.28, 5.25, "*")
arrow(ax, (7.8, 3.7), (7.8, 3.05), NAVY)
arrow(ax, (5.0, 3.05), (6.5, 4.4), PURPLE, rad=0.15)
ax.text(4.9, 3.85, "1  *", fontsize=7, color=PURPLE)
save(fig, "fig-class.png")

# ---------- 8 ER ----------
fig, ax = plt.subplots(figsize=(11.6, 6.6))
ax.set_xlim(0, 12)
ax.set_ylim(0, 7)
ax.axis("off")
title(ax, "Entity-Relationship (ER) Diagram")


def ent(x, y, w, h, name, fields, c):
    rbox(ax, x, y + h - 0.42, w, 0.42, name, c, c, 8)
    box = FancyBboxPatch((x, y), w, h - 0.42, boxstyle="round,pad=0.01,rounding_size=0.04",
                         facecolor="white", edgecolor=c, linewidth=1.3)
    ax.add_patch(box)
    ax.text(x + 0.1, y + h - 0.55, "\n".join(fields), ha="left", va="top", fontsize=6.4, family="monospace")


ent(0.3, 4.55, 2.55, 2.15, "users", ["PK id", "username", "password_hash", "role"], NAVY)
ent(4.7, 4.7, 2.7, 2.0, "agencies", ["PK id", "name", "slug", "color"], TEAL)
ent(8.7, 4.55, 2.85, 2.15, "departments", ["PK id", "FK agency_id", "name", "description"], GREEN)
ent(3.6, 1.85, 3.15, 2.35, "projects", ["PK id", "FK department_id", "code, title", "status, progress", "expected_date", "lat, lng"], COPPER)
ent(0.35, 0.25, 2.7, 1.9, "project_images", ["PK id", "FK project_id", "file_path", "is_cover"], PURPLE)
ent(8.55, 0.25, 2.95, 1.9, "project_updates", ["PK id", "FK project_id", "progress", "note, created_at"], GOLD)
arrow(ax, (7.4, 5.6), (8.7, 5.6), TEAL)
ax.text(7.9, 5.75, "1", fontsize=7, color=TEAL)
ax.text(8.35, 5.75, "N", fontsize=7, color=TEAL)
arrow(ax, (10.1, 4.55), (6.6, 4.2), GREEN)
ax.text(8.4, 4.35, "1 — N", fontsize=7, color=GREEN)
arrow(ax, (3.6, 2.6), (3.05, 1.4), PURPLE)
ax.text(2.9, 2.05, "1-N", fontsize=7, color=PURPLE)
arrow(ax, (6.75, 2.5), (8.55, 1.7), GOLD)
ax.text(7.7, 2.2, "1-N", fontsize=7, color=GOLD)
save(fig, "fig-er.png")

print("all diagrams ok")
