from pathlib import Path
from pywinauto import Application

def launch_application(app_path: str):
    executable = Path(app_path)

    if not executable.is_file():
        raise FileNotFoundError(f"Application not found: {executable}")

    app = Application(backend="uia").start(
        str(executable),
        wait_for_idle=True,
        timeout=30,
    )

    process_id = app.process
    window = app.top_window()
    window.wait("visible", timeout=30)

    print(f"Started process ID: {process_id}")
    print(f"Window title: {window.window_text()}")

    return app, window


if __name__ == "__main__":
    app, window = launch_application(
        r"C:\Program Files (x86)\IDriveWindows\id_win.exe"
    )