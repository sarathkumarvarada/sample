import time

import allure
import pytest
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
# login.child_window(auto_id="unameTxtBox", control_type="Edit").set_edit_text("saratkumar.varada+8@idrive.com")
# login.child_window(auto_id="passwordBox", control_type="Edit").set_edit_text("t3stP@ss")
# login.child_window(auto_id="SignInButton", control_type="Button").click()

# time.sleep(15)

server_backup = window.child_window(
    auto_id="serverButton",
    control_type="RadioButton",
)

# Select the radio button
server_backup.select()

time.sleep(10)

# vmware_button = window.child_window(
#     auto_id="AdvBkpVMwareBtn",
#     control_type="Button",
# )

# vmware_button.wait("exists", timeout=10)
# vmware_button.click_input()
# print("Clicked Advanced Backup VMware.")

popup = window.child_window(
    class_name="ServerPopup",
    control_type="Custom",
)
popup.wait("exists visible enabled", timeout=30)

for child in popup.descendants():
    info = child.element_info
    print(
        f"type={info.control_type!r}, name={info.name!r}, "
        f"class={info.class_name!r}, rect={child.rectangle()}"
    )

vmware = popup.child_window(title="VMware", control_type="Text")
vmware.wait("exists visible enabled", timeout=10)
vmware.click_input()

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
Password = window.child_window(
    auto_id="passwordBox",
    control_type="Edit",
)
Password.set_edit_text("Stream#123")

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

time.sleep(3)

searchbox = window.child_window(
    auto_id="VMSearchTextBox",
    control_type="Edit",
)

collapsed_search = window.child_window(
    auto_id="VMSearchCollapsedImg",
    control_type="Image",
)

if not searchbox.exists(timeout=0) or not searchbox.is_visible():
    collapsed_search.wait("exists visible enabled", timeout=10)
    collapsed_search.click_input()

searchbox.wait("exists visible enabled", timeout=10)
searchbox.set_edit_text("sarat-test")
send_keys("{ENTER}")

time.sleep(3)


checkboxes = [
    c for c in window.descendants(control_type="CheckBox")
    if c.element_info.automation_id == "Expander1"
    and c.is_visible()
    and c.is_enabled()
]
target = checkboxes[2]
if target.get_toggle_state() != 1:  # 1 = checked
    target.click_input()

time.sleep(2)

# To click on Schedule button
window.child_window(
    title="BtnScheduleNow",
    control_type="Button"
).click_input()

time.sleep(3)

start_immediately = window.child_window(
    auto_id="immediateChkBox",
    control_type="CheckBox",
)

start_immediately.wait("exists", timeout=10)
start_immediately.click_input()

#click on save button to initiate backup

window.child_window(
    auto_id="SaveChangesBtn",
    control_type="Button",
).wait("exists visible enabled", timeout=10)

window.child_window(
    auto_id="SaveChangesBtn",
    control_type="Button",
).click_input()

time.sleep(3)
# once backup scheduled, click on Back button to come back to VMware Backup tab

window.child_window(
    title="SchedularBackBtn",
    control_type="Button"
).click_input()