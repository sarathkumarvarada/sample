import os
import shutil
import subprocess
import time
from pathlib import Path

import allure
import pytest
from pywinauto import Application, Desktop


EXE_PATH = os.environ.get(
    "IDRIVE_EXE",
    r"C:\Program Files (x86)\IDriveWindows\id_win.exe",
)
RESULTS_DIR = Path("allure-results")
REPORT_DIR = Path("allure-report")


@pytest.fixture
def window():
    assert Path(EXE_PATH).is_file(), f"IDrive executable not found: {EXE_PATH}"

    app = Application(backend="uia").start(EXE_PATH)

    idrive_window = Desktop(backend="uia").window(title_re=".*IDrive.*")
    idrive_window.wait("visible", timeout=30)

    process_id = idrive_window.element_info.process_id
    app = Application(backend="uia").connect(process=process_id)
    idrive_window = app.window(handle=idrive_window.handle)

    yield idrive_window


@allure.feature("IDrive")
@allure.story("Server backup")
def test_select_vmware_and_connect(window):
    email = os.environ.get("saratkumar.varada+001@idrive.com")
    password = os.environ.get("t3stP@ss")
    assert email, "Set the IDRIVE_EMAIL environment variable"
    assert password, "Set the IDRIVE_PASSWORD environment variable"

    with allure.step("Sign in to IDrive"):
        login = window.child_window(auto_id="loginControl", control_type="Custom")
        login.wait("exists", timeout=20)

        username_box = login.child_window(
            auto_id="unameTxtBox", control_type="Edit"
        )
        password_box = login.child_window(
            auto_id="passwordBox", control_type="Edit"
        )
        sign_in_button = login.child_window(
            auto_id="SignInButton", control_type="Button"
        )

        assert username_box.exists(), "Username field not found"
        assert password_box.exists(), "Password field not found"
        assert sign_in_button.exists(), "Sign in button not found"

        username_box.set_edit_text(email)
        password_box.set_edit_text(password)
        sign_in_button.click_input()

    with allure.step("Open Server Backup"):
        server_button = window.child_window(
            auto_id="serverButton",
            control_type="RadioButton",
        )
        server_button.wait("exists", timeout=30)
        assert server_button.is_enabled(), "Server Backup option is disabled"
        server_button.click_input()

    with allure.step("Select VMware"):
        vmware = window.child_window(title="VMware", control_type="Button")
        vmware.wait("exists", timeout=30)
        assert vmware.is_enabled(), "VMware option is disabled"
        vmware.click_input()

    with allure.step("Click Connect"):
        connect_button = window.child_window(
            title="Connect",
            control_type="Button",
        )
        connect_button.wait("exists", timeout=30)
        assert connect_button.is_enabled(), "Connect button is disabled"
        connect_button.click_input()

    # TODO: Assert the app's actual success indicator here
    # (for example, a confirmation message or the next screen's unique control).


if __name__ == "__main__":
    if RESULTS_DIR.exists():
        shutil.rmtree(RESULTS_DIR)

    exit_code = pytest.main([
        "-v",
        "--alluredir", str(RESULTS_DIR),
        __file__,
    ])

    # Generate a browsable HTML report, even when a test fails.
    subprocess.run([
        "allure", "generate",
        str(RESULTS_DIR),
        "-o", str(REPORT_DIR),
        "--clean",
    ], check=True)

    print(f"Allure report generated at: {REPORT_DIR.resolve()}")
    raise SystemExit(exit_code)