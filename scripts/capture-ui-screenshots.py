# -*- coding: utf-8 -*-
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(r"c:\Users\a\OneDrive\Desktop\الطلاب\اسيل مبروك الرشيدي 202308711")
OUT = ROOT / "التقرير النهائي" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
BASE = "http://127.0.0.1:8080"

SHOTS = [
    ("ui-home-map.png", "/", False, None),
    ("ui-home-catalog.png", "/", True, None),
    ("ui-project.png", "/project.php?id=6", False, None),
    ("ui-alerts.png", "/alerts.php", False, None),
    ("ui-structure.png", "/structure.php", False, None),
    ("ui-login.png", "/admin/login.php", False, None),
    ("ui-admin-dashboard.png", "/admin/index.php", False, True),
    ("ui-admin-projects.png", "/admin/projects.php", False, True),
    ("ui-admin-form.png", "/admin/project-form.php?id=6", False, True),
]


def shot(page, name, full):
    path = OUT / name
    page.screenshot(path=str(path), full_page=full)
    print("saved", path.name, path.stat().st_size)


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    context = browser.new_context(
        viewport={"width": 1440, "height": 900},
        locale="ar-SA",
        device_scale_factor=1,
    )
    page = context.new_page()
    page.goto(f"{BASE}/", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(1500)
    shot(page, "ui-home-map.png", False)
    page.evaluate("const el=document.querySelector('#list'); window.scrollTo(0, el ? el.offsetTop - 70 : 1100)")
    page.wait_for_timeout(400)
    shot(page, "ui-home-catalog.png", False)

    page.goto(f"{BASE}/project.php?id=6", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(800)
    shot(page, "ui-project.png", False)

    page.goto(f"{BASE}/alerts.php", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(600)
    shot(page, "ui-alerts.png", False)

    page.goto(f"{BASE}/structure.php", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(600)
    shot(page, "ui-structure.png", False)

    page.goto(f"{BASE}/admin/login.php", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(400)
    shot(page, "ui-login.png", False)

    page.fill('input[name="username"]', "admin")
    page.fill('input[name="password"]', "Admin@2026")
    page.click('button[type="submit"]')
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(800)
    shot(page, "ui-admin-dashboard.png", False)

    page.goto(f"{BASE}/admin/projects.php", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(500)
    shot(page, "ui-admin-projects.png", False)

    page.goto(f"{BASE}/admin/project-form.php?id=6", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(500)
    shot(page, "ui-admin-form.png", False)

    browser.close()
    print("all ui screenshots ok")
