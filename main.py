"""KeyPresser -- точка входа.

Запуск:  pythonw main.py   (без консоли)  или  python main.py
"""

import ctypes
import sys


def _enable_dpi_awareness() -> None:
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)   # per-monitor DPI
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


def main() -> int:
    if sys.platform != "win32":
        print("KeyPresser работает только на Windows (использует WinAPI SendInput).")
        return 2
    _enable_dpi_awareness()

    import instance

    # Вторая копия запрещена: глобальные хоткеи достаются только первой, и вторая
    # молча не реагировала бы на F6. Проверяем два признака: мьютекс и уже
    # открытое окно KeyPresser (старые сборки мьютекса не ставили).
    if not instance.acquire() or instance.find_existing_window():
        import tkinter as tk
        from tkinter import messagebox

        import i18n
        import profiles
        import winutil

        i18n.set_language(profiles.load_settings().get("language",
                                                      i18n.DEFAULT_LANGUAGE))
        hwnd = instance.find_existing_window()
        if hwnd:
            winutil.activate(hwnd)
        probe = tk.Tk()
        probe.withdraw()
        messagebox.showinfo(i18n.t("inst.title"), i18n.t("inst.blocked"))
        probe.destroy()
        return 0

    from gui import App
    App().mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
