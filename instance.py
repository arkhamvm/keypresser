"""Единственный экземпляр приложения и перезапуск с правами администратора."""

import ctypes
import sys
from ctypes import wintypes
from pathlib import Path

kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)

ERROR_ALREADY_EXISTS = 183
ERROR_ACCESS_DENIED = 5
ERROR_CANCELLED = 1223
SW_SHOWNORMAL = 1

MUTEX_NAME = "KeyPresser.SingleInstance.v1"
WINDOW_TITLE = "KeyPresser"

_handle = None


def acquire() -> bool:
    """True -- мы единственный экземпляр.

    Мьютекс, созданный повышенным процессом, обычному открыть не дадут
    (ACCESS_DENIED) -- это тоже значит "уже запущено", а не "свободно".
    """
    global _handle
    if _handle:
        return True
    handle = kernel32.CreateMutexW(None, False, MUTEX_NAME)
    err = ctypes.get_last_error()
    if handle and err != ERROR_ALREADY_EXISTS:
        _handle = handle
        return True
    if handle:
        kernel32.CloseHandle(handle)
    return False


def release() -> None:
    """Отпустить мьютекс -- нужно перед передачей эстафеты новому процессу."""
    global _handle
    if _handle:
        kernel32.CloseHandle(_handle)
        _handle = None


def find_existing_window() -> int:
    """Окно уже запущенного экземпляра (чтобы вытащить его на передний план)."""
    import winutil
    for hwnd, title in winutil.list_windows():
        if title == WINDOW_TITLE or title.startswith(WINDOW_TITLE + " "):
            return hwnd
    return 0


def _launch_target() -> tuple[str, str]:
    """(что запускать, аргументы) для текущего способа запуска."""
    if getattr(sys, "frozen", False):
        return sys.executable, ""
    exe = Path(sys.executable)
    pythonw = exe.with_name("pythonw.exe")          # без консольного окна
    script = Path(sys.argv[0]).resolve()
    return str(pythonw if pythonw.exists() else exe), f'"{script}"'


def relaunch_as_admin() -> tuple[bool, str]:
    """Запустить себя же через UAC. (успех, текст ошибки).

    Мьютекс отпускаем до запуска, иначе новый процесс решит, что копия уже
    работает. Если пользователь отказал в UAC -- забираем мьютекс назад.
    """
    exe, params = _launch_target()
    release()
    result = shell32.ShellExecuteW(None, "runas", exe, params or None,
                                   str(Path(exe).parent), SW_SHOWNORMAL)
    if result > 32:
        return True, ""
    acquire()                                       # остаёмся работать как были
    if result == ERROR_CANCELLED:
        return False, "UAC: отказано"
    return False, f"ShellExecute -> {result}"
