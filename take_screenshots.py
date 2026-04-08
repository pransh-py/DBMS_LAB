from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8000"

pages_to_capture = [
    ("", "dashboard"),
    ("/students/", "student_list"),
    ("/students/add/", "student_add_form"),
    ("/events/", "event_list"),
    ("/events/add/", "event_add_form"),
    ("/categories/", "category_list"),
    ("/organizers/", "organizer_list"),
    ("/registrations/", "registration_list"),
    ("/attendance/", "attendance_list"),
    ("/payments/", "payment_list"),
    ("/certificates/", "certificate_list"),
    ("/students/1/delete/", "delete_confirmation"),
]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 800})

    for path, name in pages_to_capture:
        url = f"{BASE}{path}"
        page.goto(url, wait_until="networkidle")
        page.screenshot(path=f"screenshots/{name}.png", full_page=True)
        print(f"Captured: {name}.png")

    browser.close()

print("All screenshots captured!")
