from getpass import getpass
import time
from pywinauto import Application
from pywinauto import Desktop, Application

# process_id = 26508  # Replace with the current IDrive process ID

app=Application(backend="uia").start("C:\Program Files (x86)\IDriveWindows\id_win.exe")

time.sleep(10)

matches = [
    w for w in Desktop(backend="uia").windows()
    if "IDrive" in w.window_text()
]

if not matches:
    raise RuntimeError("IDrive window not found. Make sure IDrive is open.")

process_id = matches[0].element_info.process_id
print(f"IDrive process ID: {process_id}")

app = Application(backend="uia").connect(process=process_id)
window = app.top_window()

time.sleep(10)

login = window.child_window(auto_id="loginControl", control_type="Custom")

login.child_window(auto_id="unameTxtBox", control_type="Edit").set_edit_text("saratkumar.varada+001@idrive.com")
login.child_window(auto_id="passwordBox", control_type="Edit").set_edit_text("t3stP@ss")
login.child_window(auto_id="SignInButton", control_type="Button").click()

print("Sign-in button clicked.")