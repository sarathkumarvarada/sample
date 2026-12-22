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

time.sleep(10)

login = window.child_window(auto_id="loginControl", control_type="Custom")
login.child_window(auto_id="unameTxtBox", control_type="Edit").set_edit_text("saratkumar.varada+001@idrive.com")
login.child_window(auto_id="passwordBox", control_type="Edit").set_edit_text("t3stp@ss")
login.child_window(auto_id="SignInButton", control_type="Button").click()


time.sleep(30)
# window.child_window(
#     auto_id="serverButton",
#     control_type="RadioButton"
# ).click_input()

server_backup = window.child_window(
    auto_id="serverButton",
    control_type="RadioButton",
)

# Select the radio button
server_backup.select()

time.sleep(10)
# vmware_buttons = window.descendants(
#     title="VMware",
#     control_type="Button"
# )

# print(f"Matching buttons: {len(vmware_buttons)}")

# if len(vmware_buttons) == 1:
#     vmware_buttons[0].click()
#     print("Clicked VMware.")
# else:
#     print(f"Expected one VMware button; found {len(vmware_buttons)}")

vmware_button = window.child_window(
    auto_id="AdvBkpVMwareBtn",
    control_type="Button",
)

vmware_button.wait("exists", timeout=10)
vmware_button.click_input()
print("Clicked Advanced Backup VMware.")

time.sleep(20)

combos = [
    c for c in window.descendants(control_type="ComboBox")
    if c.element_info.automation_id == "comboBox"
]

assert len(combos) >= 1, "No matching ComboBox found"

combo = combos[0]  # Change the index if this is not the intended ComboBox
combo.click_input()
send_keys("^a")  # Select existing text
send_keys("192.168.6.66", with_spaces=True)
time.sleep(10)

#Enter username
UserName = window.child_window(
    auto_id="UsernameBox",
    control_type="Edit",
)
UserName.set_edit_text("root")

time.sleep(10)
#Enter vmware password
UserName = window.child_window(
    auto_id="passwordBox",
    control_type="Edit",
)
UserName.set_edit_text("Stream#123")

# clicking connect button
window.child_window(
    title="Connect",
    control_type="Button"
).click_input()

time.sleep(30)

#To select the VM to take backup
checkboxes = [
    c for c in window.descendants(control_type="CheckBox")
    if c.element_info.automation_id == "Expander1"
]

state = checkboxes[0].get_toggle_state()
print(state)
is_partial = state == 2
print("Toggle state:", state)
print("Partially checked:", is_partial)

if(is_partial==True):
    checkboxes[0].click_input()

for i, c in enumerate(checkboxes):
    print(i, c.rectangle(), c.get_toggle_state())
    target = checkboxes[3]  # Replace with the index you identified
target.click_input()
# To click on Schedule button
window.child_window(
    title="BtnScheduleNow",
    control_type="Button"
).click_input()

time.sleep(3)
#start immediate checkbox
# window.child_window(
#     title="immediateChkBox",
#     control_type="CheckBox"
# ).click_input()

start_immediately = window.child_window(
    auto_id="immediateChkBox",
    control_type="CheckBox",
)

start_immediately.wait("exists", timeout=10)
start_immediately.click_input()

#click on save button to initiate backup

window.child_window(
    title="SaveChangesBtn",
    control_type="Button"
).click_input()

time.sleep(3)
# once backup scheduled, click on Back button to come back to VMware Backup tab

window.child_window(
    title="SchedularBackBtn",
    control_type="Button"
).click_input()




