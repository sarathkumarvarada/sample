import time
import pytest
import allure

from pywinauto import Application, Desktop
from pywinauto.keyboard import send_keys

app=Application(backend="uia").start(r"C:\Program Files (x86)\IDriveWindows\id_win.exe")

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

time.sleep(5)

# login = window.child_window(auto_id="loginControl", control_type="Custom")
# login.child_window(auto_id="unameTxtBox", control_type="Edit").set_edit_text("saratkumar.varada+001@idrive.com")
# login.child_window(auto_id="passwordBox", control_type="Edit").set_edit_text("t3stp@ss")
# login.child_window(auto_id="SignInButton", control_type="Button").click()

# time.sleep(15)

# server_backup = window.child_window(
#     auto_id="serverButton",
#     control_type="RadioButton",
# )

# # Select the radio button
# server_backup.select()

# time.sleep(10)

# vmware_button = window.child_window(
#     auto_id="AdvBkpVMwareBtn",
#     control_type="Button",
# )

# vmware_button.wait("exists", timeout=10)
# vmware_button.click_input()
# print("Clicked Advanced Backup VMware.")

# time.sleep(20)

# combos = [
#     c for c in window.descendants(control_type="ComboBox")
#     if c.element_info.automation_id == "comboBox"
# ]

# assert len(combos) >= 1, "No matching ComboBox found"

# combo = combos[0]  # Change the index if this is not the intended ComboBox
# combo.click_input()
# send_keys("^a")  # Select existing text
# send_keys("192.168.6.66", with_spaces=True)
# time.sleep(10)

# #Enter username
# UserName = window.child_window(
#     auto_id="UsernameBox",
#     control_type="Edit",
# )
# UserName.set_edit_text("root")

# time.sleep(10)
# #Enter vmware password
# UserName = window.child_window(
#     auto_id="passwordBox",
#     control_type="Edit",
# )
# UserName.set_edit_text("Stream#123")

# # clicking connect button
# window.child_window(
#     title="Connect",
#     control_type="Button"
# ).click_input()

time.sleep(30)

#Selecting Local backup Radio button

VMware_Local_Backup_Radiobutton=window.child_window(
    auto_id="rbtnLocal",
    control_type="RadioButton"
)
VMware_Local_Backup_Radiobutton.select()

