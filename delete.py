
import time
from pywinauto import Application

process_id = 27512  # Replace with IDrive's current process ID
app = Application(backend="uia").connect(process=process_id)
window = app.top_window()

time.sleep(10)



# expanders = [
#     e for e in window.descendants(control_type="Image")
#     if e.element_info.automation_id == "VMWRestExpandPath"
#     and e.is_visible()
#     and e.is_enabled()
# ]

# print(f"Found {len(expanders)} expanders")

# index_to_expand = 2  # Third expander; indexes start at 0
# if index_to_expand >= len(expanders):
#     raise IndexError(
#         f"Expander index {index_to_expand} is unavailable; "
#         f"only {len(expanders)} found"
#     )

# expanders[index_to_expand].click_input()
# time.sleep(2)

# # Get checkboxes in the VMware tree.
# tree = window.child_window(auto_id="_tree2", control_type="DataGrid")
# tree.wait("exists visible enabled", timeout=10)
# checkboxes = tree.descendants(control_type="CheckBox")

# print(f"Checkboxes in tree: {len(checkboxes)}")
# for i, checkbox in enumerate(checkboxes):
#     print(
#         i,
#         repr(checkbox.element_info.name),
#         repr(checkbox.element_info.automation_id),
#         "state:", checkbox.get_toggle_state(),
#     )

# index_to_click = 2  # Third checkbox; change after reviewing the list
# if index_to_click >= len(checkboxes):
#     raise IndexError(
#         f"Checkbox index {index_to_click} is unavailable; "
#         f"only {len(checkboxes)} found"
#     )

# checkboxes[index_to_click].click_input()
# print(f"Clicked checkbox {index_to_click}")

# Keep the parent expander selected by its current index.
# index_to_expand = 2  # Third expander; indexes start at 0

# expanders = [
#     e for e in window.descendants(control_type="Image")
#     if e.element_info.automation_id == "VMWRestExpandPath"
#     and e.is_visible()
#     and e.is_enabled()
# ]

# print(f"Found {len(expanders)} expanders")
# if index_to_expand >= len(expanders):
#     raise IndexError(f"Only {len(expanders)} expanders found")

# parent_expander = expanders[index_to_expand]

# # The parent expander is inside Button -> Custom -> DataItem -> DataGrid.
# parent_tree_item = parent_expander.parent().parent().parent()

# # Get and remember the checkbox on the parent row.
# parent_boxes = parent_tree_item.descendants(control_type="CheckBox")
# if not parent_boxes:
#     raise RuntimeError("Parent row checkbox not found")

# parent_runtime_id = tuple(parent_boxes[0].element_info.runtime_id)

# # Expand the parent, then collect checkboxes exposed in the tree.
# parent_expander.click_input()
# time.sleep(2)

# tree = window.child_window(auto_id="_tree2", control_type="DataGrid")
# child_checkboxes = [
#     checkbox for checkbox in tree.descendants(control_type="CheckBox")
#     if tuple(checkbox.element_info.runtime_id) != parent_runtime_id
# ]

# print(f"Child checkboxes found: {len(child_checkboxes)}")
# for i, checkbox in enumerate(child_checkboxes):
#     print(i, checkbox.get_toggle_state())

# if not child_checkboxes:
#     raise RuntimeError("No child checkboxes found under the expanded tree")

# child_index = 0
# child_checkboxes[child_index].click_input()
# print("Clicked child checkbox", child_index)

# parent_tree_item is the DataItem for the row whose expander you clicked
tree = window.child_window(auto_id="_tree2", control_type="DataGrid")

# Select the first visible expander.
expanders = [
    e for e in tree.descendants(control_type="Image")
    if e.element_info.automation_id == "VMWRestExpandPath"
    and e.is_visible()
    and e.is_enabled()
]

if not expanders:
    raise RuntimeError("No visible expanders found")

tree_index = 0
expanders[tree_index].click_input()
time.sleep(3)

# Re-query after the UI updates; don't reuse the old rows list.
tree = window.child_window(auto_id="_tree2", control_type="DataGrid")
rows = tree.descendants(control_type="DataItem")
print("Rows after expansion:", len(rows))

for i, row in enumerate(rows):
    boxes = row.descendants(control_type="CheckBox")
    print(i, "checkboxes:", len(boxes))

# Choose a row by its current index (0-based).
vm_index = 1
if vm_index >= len(rows):
    raise IndexError(f"Only {len(rows)} rows are currently visible")

boxes = rows[vm_index].descendants(control_type="CheckBox")
if not boxes:
    raise RuntimeError(f"No checkbox in row {vm_index}")

checkbox = boxes[0]
if checkbox.get_toggle_state() != 1:
    checkbox.click_input()

print("Selected row", vm_index)