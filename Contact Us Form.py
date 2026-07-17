#1. Launch browser
#2. Navigate to url 'http://automationexercise.com'
#3. Verify that home page is visible successfully
#4. Click on 'Contact Us' button
#5. Verify 'GET IN TOUCH' is visible
#6. Enter name, email, subject and message
#7. Upload file
#8. Click 'Submit' button
#9. Click OK button
#10. Verify success message 'Success! Your details have been submitted successfully.' is visible
#11. Click 'Home' button and verify that landed to home page successfully


from playwright.sync_api import sync_playwright, expect


def test_contact_us():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://automationexercise.com/")
        expect(page).to_have_title("Automation Exercise")

        page.get_by_role("link", name="Contact us").click()
        expect(page.get_by_text("Get In Touch")).to_be_visible()

        page.wait_for_load_state("networkidle")

        page.locator('[data-qa="name"]').fill("test")
        page.locator('[data-qa="email"]').fill("test@example.com")
        page.locator('[data-qa="subject"]').fill("test")
        page.locator('[data-qa="message"]').fill("test message")

        page.locator('input[name="upload_file"]').set_input_files(
            r"C:\Users\fabio\Desktop\Pirata\Test case8 automation exercise contact us form\test_file.odt"
        )

        expect(page.locator('input[name="upload_file"]')).to_have_value(
            r"C:\fakepath\test_file.odt"
        )

        submit_button = page.locator('[data-qa="submit-button"]')
        expect(submit_button).to_be_visible()

        page.once("dialog", lambda dialog: dialog.accept())
        submit_button.click()

        expect(page.locator("#contact-page .status.alert.alert-success")).to_have_text(
            "Success! Your details have been submitted successfully."
        )

        page.locator("a.btn.btn-success").click()
        expect(page).to_have_title("Automation Exercise")

        browser.close()