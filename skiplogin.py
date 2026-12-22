from Pages.Idrive_login_page import Idrive_LoginPage


@pytest.fixture
def logged_in_window(app_window):
    process_id, window = app_window
    login_page = Idrive_LoginPage(window)

    user_details = login_page.user_details

    if not user_details.exists(timeout=1) or not user_details.is_visible():
        login_page.sign_in(
            os.environ["IDRIVE_USERNAME"],
            os.environ["IDRIVE_PASSWORD"],
        )
        user_details.wait("exists enabled visible", timeout=60)

    return process_id, window
Then change your VMware test to request logged_in_window and remove its explicit login steps:
def test_vmware_online_backup(logged_in_window):
    process_id, window = logged_in_window
    backup_page = VmwareOnlineBackupPage(window)

    # Continue with the VMware backup steps...
If UserDetails is visible, the fixture skips login; otherwise, it signs in and waits for the button to appear.

      
7:14 PM