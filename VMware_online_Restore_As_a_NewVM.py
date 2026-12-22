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

# time.sleep(5)

# login = window.child_window(auto_id="loginControl", control_type="Custom")
# login.child_window(auto_id="unameTxtBox", control_type="Edit").set_edit_text("saratkumar.varada+001@idrive.com")
# login.child_window(auto_id="passwordBox", control_type="Edit").set_edit_text("t3stp@ss")
# login.child_window(auto_id="SignInButton", control_type="Button").click()

time.sleep(8)

server_backup = window.child_window(
    auto_id="serverButton",
    control_type="RadioButton",
)

# Select the radio button
server_backup.select()

time.sleep(5)

vmware_button = window.child_window(
    auto_id="AdvBkpVMwareBtn",
    control_type="Button",
)

vmware_button.wait("exists", timeout=10)
vmware_button.click_input()
print("Clicked Advanced Backup VMware.")

time.sleep(5)

Vmware_RestoreTab=window.child_window(
    auto_id="RestoreTab",
    control_type="RadioButton"
)
Vmware_RestoreTab.click_input();

#------------------------------------------------------------------

#Expand the Vmware Restore Tree structure and select a VM to Restore
#---------------------------------------------------------------------

time.sleep(3)
window.child_window(
    title="VMWRestExpandPath",
    control_type="Image"
).click_input()

time.sleep(5)

# Getting all Tree structures in the list
# VMware_Restore_expanders = [
#     e for e in window.descendants(control_type="Image")
#     if e.element_info.automation_id == "VMWRestExpandPath"
#     and e.is_visible()
#     and e.is_enabled()
# ]
# Treelength=len(VMware_Restore_expanders)
# index_to_click=3
# if index_to_click < Treelength:
#     VMware_Restore_expanders[index_to_click].select()

#select the ESXI IP address for restore

VMware_Restore_List_checkboxes = [
    checkbox
    for checkbox in window.descendants(control_type="CheckBox")
    if checkbox.element_info.automation_id == "VMWRestNodeChkBox"
    and checkbox.is_visible()
    and checkbox.is_enabled()
]

index_to_click = 4  # Third checkbox; 

if not 0 <= index_to_click < len(VMware_Restore_List_checkboxes):
    raise IndexError(
        f"Index {index_to_click} is out of range; found {len(VMware_Restore_List_checkboxes)} checkboxes"
    )

target = VMware_Restore_List_checkboxes[index_to_click]
if target.get_toggle_state() != 1:  # 1 means already checked
    target.click_input()

#Click Next to navigate to Actual restore page

VMware_restore_next_button=window.child_window(
    auto_id="VMWRestNextBtn",
    control_type="Button"
)

if VMware_restore_next_button.exists(timeout=0) and VMware_restore_next_button.is_enabled():
    VMware_restore_next_button.click_input()


#Click on Next button to navigate to datastore page

VMware_restore_datastore_next_button=window.child_window(
    auto_id="VMWRestWindowNextBtn",
    control_type="Button"
)

if VMware_restore_datastore_next_button.exists(timeout=0) and VMware_restore_datastore_next_button.is_enabled():
    VMware_restore_datastore_next_button.click_input()

time.sleep(5)
#VMware Restore login
combos = [
    c for c in window.descendants(control_type="ComboBox")
    if c.element_info.automation_id == "comboBoxIPAddress"
]

assert len(combos) >= 1, "No matching ComboBox found"

combo = combos[0]  # Change the index if this is not the intended ComboBox
combo.click_input()
send_keys("^a")  # Select existing text
send_keys("192.168.6.66", with_spaces=True)
time.sleep(10)

#Enter username
UserName = window.child_window(
    auto_id="UsernameField",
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
    auto_id="VMWRestLoginBtn",
    control_type="Button"
).click_input()

#After clicking connect button it will wait until connecting close button disappears

# connecting_close = window.child_window(
#     auto_id="VMWRestLoginConnectingCloseBtnImg",
#     control_type="Image",
# )

# connecting_close.wait_not("exists", timeout=60)

time.sleep(40)

#After connecting to ESXI server, based on datastore selection will click Next button

def has_selected_datastore(window):
    combo = window.child_window(
        auto_id="VMWRestDatastoreSelComboBox",
        control_type="ComboBox",
    )

    if not combo.exists(timeout=0) or not combo.is_enabled():
        return False

    return bool(combo.get_selection())


if has_selected_datastore(window):
    print("A datastore is selected; continue.")

#selecting Power on state checkbox

vmware_poweron_checkbox=window.child_window(
    auto_id="VMWRestPowerOnCheckBox",
    control_type="CheckBox"
)
vmware_poweron_checkbox.click_input()

#clicking Next button for Restore

Vmware_restore_Next_button=window.child_window(
    auto_id="VMWRestWindowNextBtn",
    control_type="Button"
)

Vmware_restore_Next_button.click_input()

#Renaming the VM to restore
Vmware_restore_rename = window.child_window(
    auto_id="VMWRestWindowRestoreAsText",
    control_type="Text",
)
Vmware_restore_rename.wait("exists visible enabled", timeout=10)
Vmware_restore_rename.click_input()

new_vm_name = window.child_window(
    auto_id="VMWRestoreWindowNewVMTextBox",
    control_type="Edit",
)
new_vm_name.wait("exists visible enabled", timeout=10)
new_vm_name.set_edit_text("Idrive_automation")

#To click Finish button
finish_button = window.child_window(
    auto_id="VMWRestFinishBtn",
    control_type="Button",
)

finish_button.wait("exists visible enabled", timeout=10)
finish_button.click_input()