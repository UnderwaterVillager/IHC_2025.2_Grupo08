from selenium.webdriver.common.by import By

class TestBase:
    def __init__(self, driver):
        self.driver = driver
        self.files = {
            "popup": "popup.html",
            "checklist": "projectChecklist.html",
        }

    # Iniciei
    def enter(self, page):
        print(f"Oi, I entered {page}!")
        self.driver.get(f"file:///../{page}")

    def check_errors():
        print("Oi, I'm checking errors")
        ...

    def clean_check_erros():
        print("Oi, I'm cleaning error checking")
        ...

    def checkbox_highlight(box):
        print(f"Oi, I'm highlighting checkbox {box}")
        ...

    def clean_checkbox_highlight(box):
        print(f"Oi, I cleaned highlight from checkbox {box}")
        ...

    def see_checklist(self):
        # Loaded JQuery
        check_input = self.driver.find_element(By.NAME, "checkbox_input")
        check_input.click()
        print(f"Oi, I opened checklist")
        ...

    def mark_checklist_checkbox(checkbox):
        print(f"Oi, I marked checkbox {checkbox}")
        ...

    def unmark_checklist_checkbox(checkbox):
        print(f"Oi, I marked checkbox {checkbox}")
        ...