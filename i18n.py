"""Локализация интерфейса. По умолчанию английский.

t("some.key", n=3) -> строка на текущем языке; если ключа нет в текущем языке,
берётся английский, если нет и там -- сам ключ (сразу видно, что забыли).
"""

LANGUAGES = {"en": "English", "ru": "Русский"}
DEFAULT_LANGUAGE = "en"

_current = DEFAULT_LANGUAGE

EN: dict[str, str] = {
    # --- общее -------------------------------------------------------------
    "app.title": "KeyPresser",
    "app.version": "version {v}",
    "lang.label": "Language:",
    "lang.changed": "Interface language: {name}",

    # --- меню --------------------------------------------------------------
    "menu.profile": "Profile",
    "menu.new": "New",
    "menu.open": "Open...",
    "menu.save": "Save",
    "menu.save_as": "Save as...",
    "menu.exit": "Exit",
    "menu.language": "Language",
    "menu.help": "Help",
    "menu.how": "How it works",

    # --- целевое окно ------------------------------------------------------
    "target.frame": "Target window",
    "target.window": "Window:",
    "target.refresh": "Refresh",
    "target.grab": "Grab active in 3 s",
    "target.none": "(not selected - send to the active window)",
    "mode.foreground": "Only while the game window is active (safe)",
    "mode.activate": "Activate the window, then press",
    "mode.post": "Background, PostMessage (not every game accepts it)",

    # --- последовательность -----------------------------------------------
    "seq.frame": "Sequence",
    "col.n": "#",
    "col.key": "Key (physical)",
    "col.act": "Action",
    "col.hold": "Hold, ms",
    "col.delay": "Delay after, ms",
    "col.rep": "Repeat",
    "col.on": "On",
    "col.cm": "Comment",
    "btn.up": "Move up",
    "btn.down": "Move down",
    "btn.dup": "Duplicate",
    "btn.toggle": "On / off",
    "btn.delete": "Delete",
    "btn.clear": "Clear all",
    "yes": "yes",
    "no": "no",

    # --- редактор шага ----------------------------------------------------
    "step.frame": "Step",
    "step.key": "Key:",
    "step.capture": "Capture key",
    "step.action": "Action:",
    "step.hold": "Hold, ms",
    "step.delay": "Delay, ms",
    "step.repeat": "Repeat",
    "step.comment": "Comment:",
    "step.add": "Add step",
    "step.apply": "Apply to selected",
    "action.tap": "press",
    "action.down": "hold down",
    "action.up": "release",
    "preview.ok": "-> sent to the game: {desc}   (scancode = physical key, "
                  "keyboard layout does not matter)",
    "preview.err": "x {err}",

    # --- запись -----------------------------------------------------------
    "rec.frame": "Recording",
    "rec.start": "Start recording",
    "rec.stop": "Stop recording",
    "rec.mouse": "record mouse buttons",
    "rec.replace": "replace the sequence (otherwise append)",
    "rec.tail": "Delay after the last step, ms:",
    "rec.off": "Recording off",
    "rec.on": "RECORDING - press keys in the game",
    "rec.progress": "RECORDING: {n} presses, last one - {key}",
    "rec.started": "Recording started. Presses and pauses are captured as they are; "
                   "hotkeys are excluded.",
    "rec.done": "Steps recorded: {n}.",
    "rec.empty": "Recording stopped: no presses captured.",
    "rec.engine_busy": "The script is running - stopping it before recording.",
    "rec.hook_failed": "could not install the keyboard hook (code {code})",
    "rec.prefix": "Recording: {msg}",

    # --- цикл -------------------------------------------------------------
    "loop.frame": "Loop and delays",
    "loop.cycles": "Loop repeats (0 = infinite):",
    "loop.cycle_delay": "Delay between loops, ms:",
    "loop.jitter": "Random delay spread, %:",
    "loop.start_delay": "Delay before start, ms:",

    # --- хоткеи -----------------------------------------------------------
    "hk.frame": "Hotkeys (work inside the game)",
    "hk.run_toggle": "Start / stop script",
    "hk.pause": "Pause / resume",
    "hk.stop": "Emergency stop",
    "hk.record_toggle": "Recording: start / stop",
    "hk.set": "Set",
    "hk.apply": "Apply hotkeys",
    "hk.assigned": "Hotkeys assigned: {list}",
    "hk.prefix": "Hotkey: {msg}",
    "hk.err.parse": "'{combo}' ({action}): {err}",
    "hk.err.busy": "{combo} is taken by another program - action '{action}' not assigned",
    "hk.err.raw": "a hotkey needs a key with a VK code, a raw scancode will not work",
    "hk.err.handler": "handler: {err}",

    # --- управление -------------------------------------------------------
    "ctl.start": "Start",
    "ctl.pause": "Pause",
    "ctl.resume": "Resume",
    "ctl.stop": "Stop",
    "log.frame": "Log",
    "status.ready": "Ready",
    "status.running": "Running",
    "status.paused": "Paused",
    "status.stopped": "Stopped",
    "status.starting": "Starting...",
    "status.waiting": "Waiting for the window",
    "status.recording": "Recording",

    # --- диалог захвата клавиши ------------------------------------------
    "dlg.step_key": "Step key",
    "dlg.hotkey": "Hotkey: {action}",
    "dlg.hint": "Press the key or the combination you need.\n"
                "Modifiers (Ctrl / Shift / Alt) can be held down.",
    "dlg.hint_mouse": "Click this area with the mouse = mouse button.",
    "dlg.hint_modifier": "A single modifier (Alt, Ctrl, Shift): press and release it.",
    "dlg.mod_not_hotkey": "a modifier alone cannot be a hotkey - add a key",
    "dlg.cancel": "Cancel",
    "dlg.unknown": "unknown key (vk {vk})",
    "msg.hk_modifier_only": "{action}: a modifier alone cannot be a hotkey. "
                            "Use a combination, for example ctrl+alt+f6.",

    # --- сообщения --------------------------------------------------------
    "msg.select_step": "Select a step in the list first.",
    "msg.numbers": "Check hold / delay / repeat.",
    "msg.settings_numbers": "Check the numeric fields.",
    "msg.clear_title": "Clear",
    "msg.clear_text": "Delete every step?",
    "msg.new_title": "New profile",
    "msg.new_text": "The current sequence will be cleared. Continue?",
    "msg.open_error": "Could not read the file:\n{err}",
    "msg.saved": "Saved: {name}",
    "msg.loaded": "Profile loaded: {name} (steps: {n})",
    "msg.new_profile": "New profile.",
    "msg.step_added": "Step {n} added: {key}",
    "msg.rec_running": "Recording is in progress - stop it first.",
    "msg.target": "Target window: {title}",
    "msg.grab_hint": "Switch to the game window - grabbing it in 3 seconds...",
    "msg.grab_fail": "Could not determine the active window.",
    "msg.admin_hint": "Hint: if the game runs as administrator, start KeyPresser as "
                      "administrator too (run_admin.bat), otherwise Windows blocks "
                      "the keystrokes.",
    "title.key": "Key",
    "title.hotkey": "Hotkey",
    "title.numbers": "Numbers",
    "title.settings": "Settings",
    "title.open": "Open profile",
    "title.save": "Save profile",
    "title.profile_filter": "KeyPresser profile",
    "title.all_files": "All files",
    "help.text":
        "1. Pick the game window (or use \"Grab active in 3 s\" for fullscreen).\n"
        "2. Build the sequence: \"Capture key\", or record live presses with\n"
        "   \"Start recording\" (F9 by default).\n"
        "3. Set hold time, delay after the step and the repeat count.\n"
        "4. Start / stop - F6, pause - F7, emergency stop - F8 (configurable).\n\n"
        "Keys are sent by physical scancode through SendInput, so the keyboard\n"
        "layout does not matter: step \"w\" is always the same physical key.\n\n"
        "If the game runs as administrator, start KeyPresser the same way,\n"
        "otherwise Windows will not let the keystrokes through (run_admin.bat).",

    # --- диагностика ------------------------------------------------------
    "diag.button": "Diagnostics (in 3 s)",
    "diag.wait": "Switch to the game window - collecting diagnostics in 3 seconds...",
    "diag.header": "--------- diagnostics ---------",
    "diag.footer": "------- end of diagnostics -------",
    "diag.file": "The same report is saved to: {path}",
    "diag.self": "KeyPresser: PID {pid}, administrator: {admin}, integrity level: {level}",
    "diag.fg": "Active window: '{title}' [class {cls}], PID {pid}, process: {exe}",
    "diag.fg_integrity": "Privileges: game process {level}, KeyPresser {own}",
    "diag.fg_higher": "The game runs with HIGHER privileges than KeyPresser, so Windows "
                      "blocks our keystrokes. This is exactly what happens when Steam is "
                      "started as administrator: the game inherits its token.",
    "diag.fg_same": "The game's privileges are not higher than ours - nothing is blocked at this level",
    "diag.fg_unknown": "Could not read the game process privileges (not a problem by "
                       "itself)",
    "diag.target": "Selected target: '{title}' (hwnd {hwnd})",
    "diag.target_none": "No target window selected - keys go to whatever window is active",
    "diag.target_is_fg": "The target window is the active one - correct",
    "diag.target_not_fg": "The target window is NOT active right now",
    "diag.mode": "Send mode: {mode}",
    "diag.test_ok": "Test keystroke (right Shift, harmless): SendInput accepted it",
    "diag.test_fail": "Test keystroke: SendInput REFUSED -> {err}",
    "diag.verdict": "VERDICT: {text}",
    "diag.verdict_admin": "Windows is blocking the input. Close KeyPresser and start it "
                          "as administrator (right-click the exe -> Run as administrator, "
                          "or run_admin.bat).",
    "diag.verdict_focus": "The game window was not active. Keys always go to the active "
                          "window, so press the start hotkey (F6) while you are in the "
                          "game, or switch the mode to 'Activate the window, then press'.",
    "diag.verdict_ok": "The input path works. If the game still ignores the keys: raise "
                       "'Hold, ms' to 80-120, check that the game reads that exact key, "
                       "and if nothing helps the game filters synthetic input (anti-cheat).",
    "selftest.button": "Send test",
    "selftest.title": "Send test",
    "selftest.hint": "The sequence is being sent into this window right now.\n"
                     "Everything that arrives is listed below.",
    "selftest.got": "Arrived ({n}): {list}",
    "selftest.none": "NOTHING arrived - the keystrokes are not being delivered even to "
                     "our own window. Run diagnostics.",
    "selftest.sending": "sending: {key}",
    "selftest.done": "done",
    "selftest.close": "Close",
    "selftest.no_steps": "Add at least one step first.",
    "err.send.title": "Input blocked",
    "inst.title": "KeyPresser is already running",
    "inst.blocked": "KeyPresser is already running.\n\nA second copy is not allowed: the "
                    "global hotkeys would go to the first one. Opening the existing "
                    "window.",
    "target.admin_mark": "ADMIN",
    "admin.ask_title": "Administrator rights needed",
    "admin.ask": "The window \"{title}\" runs with administrator rights ({level}), while "
                 "KeyPresser runs with normal rights ({own}).\n\nWindows will drop every "
                 "keystroke KeyPresser sends into that window.\n\nRestart KeyPresser as "
                 "administrator now? The current sequence and settings are kept.",
    "admin.restarting": "Restarting as administrator...",
    "admin.declined": "Left as is: keystrokes into \"{title}\" will be blocked by Windows "
                      "until KeyPresser runs as administrator.",
    "admin.failed": "Could not restart as administrator ({err}).",
    "admin.blocked_start": "The target window runs as administrator and KeyPresser does "
                           "not - Windows will block the keystrokes. Restart as "
                           "administrator.",

    # --- движок -----------------------------------------------------------
    "eng.no_steps": "No enabled steps in the sequence.",
    "eng.hold_hint": "Note: hold time {ms} ms is short. Unity/Unreal games poll the keyboard once per frame and can swallow a tap shorter than ~50 ms - try 80-120 ms.",
    "eng.step_bad": "Error in step '{key}': {err}",
    "eng.window_not_found": "Window '{title}' not found.",
    "eng.post_needs_window": "PostMessage mode needs a selected window.",
    "eng.countdown": "Starting in {sec} s",
    "eng.started": "Started.",
    "eng.cycle": "Loop {i}/{n}",
    "eng.done": "Finished: loops completed - {n}.",
    "eng.stopped": "Stopped.",
    "eng.paused": "Paused.",
    "eng.resumed": "Resumed.",
    "eng.window_inactive": "The game window is not active - waiting (no keys sent).",
    "eng.window_closed": "The target window has been closed.",
    "eng.window_active": "The window is active again - continuing.",
    "eng.step_failed": "Step {n} ({key}): {err}",

    # --- ввод -------------------------------------------------------------
    "send.rejected": "SendInput rejected (code {code}). If the game runs as "
                     "administrator, KeyPresser has to run as administrator too.",

    # --- ошибки разбора клавиш -------------------------------------------
    "keys.unknown": "unknown key: {name}",
    "keys.not_modifier": "'{name}' cannot be used as a modifier",
    "keys.empty": "no key set",
    "keys.bad_code": "cannot parse the code: {spec}",
    "keys.range": "the code must be in the range 1..255",
    "mouse.left": "LMB",
    "mouse.right": "RMB",
    "mouse.middle": "MMB",
}

RU: dict[str, str] = {
    "app.title": "KeyPresser",
    "app.version": "версия {v}",
    "lang.label": "Язык:",
    "lang.changed": "Язык интерфейса: {name}",

    "menu.profile": "Профиль",
    "menu.new": "Новый",
    "menu.open": "Открыть...",
    "menu.save": "Сохранить",
    "menu.save_as": "Сохранить как...",
    "menu.exit": "Выход",
    "menu.language": "Язык",
    "menu.help": "Справка",
    "menu.how": "Как это работает",

    "target.frame": "Целевое окно",
    "target.window": "Окно:",
    "target.refresh": "Обновить",
    "target.grab": "Взять активное через 3 с",
    "target.none": "(не выбрано - жать в активное окно)",
    "mode.foreground": "Только когда окно игры активно (безопасно)",
    "mode.activate": "Активировать окно и жать",
    "mode.post": "В фоне, PostMessage (не все игры понимают)",

    "seq.frame": "Последовательность",
    "col.n": "#",
    "col.key": "Клавиша (физическая)",
    "col.act": "Действие",
    "col.hold": "Удерж., мс",
    "col.delay": "Пауза после, мс",
    "col.rep": "Повтор",
    "col.on": "Вкл",
    "col.cm": "Комментарий",
    "btn.up": "Вверх",
    "btn.down": "Вниз",
    "btn.dup": "Дублировать",
    "btn.toggle": "Вкл / выкл",
    "btn.delete": "Удалить",
    "btn.clear": "Очистить всё",
    "yes": "да",
    "no": "нет",

    "step.frame": "Шаг",
    "step.key": "Клавиша:",
    "step.capture": "Записать клавишу",
    "step.action": "Действие:",
    "step.hold": "Удерж., мс",
    "step.delay": "Пауза, мс",
    "step.repeat": "Повтор",
    "step.comment": "Комментарий:",
    "step.add": "Добавить шаг",
    "step.apply": "Применить к выбранному",
    "action.tap": "нажать",
    "action.down": "зажать",
    "action.up": "отпустить",
    "preview.ok": "-> уйдёт в игру: {desc}   (скан-код = физическая клавиша, "
                  "раскладка не важна)",
    "preview.err": "x {err}",

    "rec.frame": "Запись нажатий",
    "rec.start": "Начать запись",
    "rec.stop": "Остановить запись",
    "rec.mouse": "писать кнопки мыши",
    "rec.replace": "заменять последовательность (иначе дописать в конец)",
    "rec.tail": "Пауза после последнего шага, мс:",
    "rec.off": "Запись выключена",
    "rec.on": "ЗАПИСЬ ИДЁТ - жмите клавиши в игре",
    "rec.progress": "ЗАПИСЬ: {n} нажатий, последнее - {key}",
    "rec.started": "Запись началась. Нажатия и паузы фиксируются как есть; "
                   "хоткеи в запись не попадают.",
    "rec.done": "Записано шагов: {n}.",
    "rec.empty": "Запись остановлена: нажатий не поймано.",
    "rec.engine_busy": "Скрипт работает - останавливаю перед записью.",
    "rec.hook_failed": "не удалось поставить хук клавиатуры (код {code})",
    "rec.prefix": "Запись: {msg}",

    "loop.frame": "Цикл и задержки",
    "loop.cycles": "Повторов цикла (0 = бесконечно):",
    "loop.cycle_delay": "Пауза между циклами, мс:",
    "loop.jitter": "Случайный разброс задержек, %:",
    "loop.start_delay": "Задержка перед стартом, мс:",

    "hk.frame": "Горячие клавиши (работают внутри игры)",
    "hk.run_toggle": "Запуск / остановка скрипта",
    "hk.pause": "Пауза / продолжить",
    "hk.stop": "Аварийный стоп",
    "hk.record_toggle": "Запись: старт / стоп",
    "hk.set": "Задать",
    "hk.apply": "Применить хоткеи",
    "hk.assigned": "Хоткеи назначены: {list}",
    "hk.prefix": "Хоткей: {msg}",
    "hk.err.parse": "'{combo}' ({action}): {err}",
    "hk.err.busy": "{combo} занят другой программой - действие '{action}' не назначено",
    "hk.err.raw": "для хоткея нужна клавиша с VK-кодом, сырой скан-код не подходит",
    "hk.err.handler": "обработчик: {err}",

    "ctl.start": "Старт",
    "ctl.pause": "Пауза",
    "ctl.resume": "Продолжить",
    "ctl.stop": "Стоп",
    "log.frame": "Журнал",
    "status.ready": "Готово",
    "status.running": "Работает",
    "status.paused": "Пауза",
    "status.stopped": "Остановлено",
    "status.starting": "Запуск...",
    "status.waiting": "Ожидание окна",
    "status.recording": "Запись",

    "dlg.step_key": "Клавиша шага",
    "dlg.hotkey": "Хоткей: {action}",
    "dlg.hint": "Нажмите нужную клавишу или комбинацию.\n"
                "Модификаторы (Ctrl / Shift / Alt) можно удерживать.",
    "dlg.hint_mouse": "Клик мышью по этой области = кнопка мыши.",
    "dlg.hint_modifier": "Одиночный модификатор (Alt, Ctrl, Shift): нажмите и отпустите его.",
    "dlg.mod_not_hotkey": "модификатор сам по себе не может быть хоткеем - добавьте клавишу",
    "dlg.cancel": "Отмена",
    "dlg.unknown": "неизвестная клавиша (vk {vk})",
    "msg.hk_modifier_only": "{action}: модификатор сам по себе не может быть хоткеем. "
                            "Используйте комбинацию, например ctrl+alt+f6.",

    "msg.select_step": "Сначала выберите шаг в списке.",
    "msg.numbers": "Проверьте удержание / паузу / повтор.",
    "msg.settings_numbers": "Проверьте числовые поля.",
    "msg.clear_title": "Очистить",
    "msg.clear_text": "Удалить все шаги?",
    "msg.new_title": "Новый профиль",
    "msg.new_text": "Текущая последовательность будет очищена. Продолжить?",
    "msg.open_error": "Не удалось прочитать файл:\n{err}",
    "msg.saved": "Сохранено: {name}",
    "msg.loaded": "Загружен профиль: {name} (шагов: {n})",
    "msg.new_profile": "Новый профиль.",
    "msg.step_added": "Добавлен шаг {n}: {key}",
    "msg.rec_running": "Идёт запись - сначала остановите её.",
    "msg.target": "Целевое окно: {title}",
    "msg.grab_hint": "Переключитесь в окно игры - заберу его через 3 секунды...",
    "msg.grab_fail": "Не удалось определить активное окно.",
    "msg.admin_hint": "Подсказка: если игра запущена от администратора, запустите "
                      "KeyPresser тоже от администратора (run_admin.bat), иначе "
                      "Windows заблокирует нажатия.",
    "title.key": "Клавиша",
    "title.hotkey": "Хоткей",
    "title.numbers": "Числа",
    "title.settings": "Настройки",
    "title.open": "Открыть профиль",
    "title.save": "Сохранить профиль",
    "title.profile_filter": "Профиль KeyPresser",
    "title.all_files": "Все файлы",
    "help.text":
        "1. Выберите окно игры (или «Взять активное через 3 с» для полного экрана).\n"
        "2. Соберите последовательность: «Записать клавишу» или запись живых\n"
        "   нажатий кнопкой «Начать запись» (по умолчанию F9).\n"
        "3. Задайте удержание, паузу после шага и число повторов.\n"
        "4. Старт/стоп - F6, пауза - F7, аварийный стоп - F8 (настраиваются).\n\n"
        "Клавиши отправляются по физическому скан-коду через SendInput,\n"
        "поэтому раскладка не мешает: шаг «w» - всегда та же физическая клавиша.\n\n"
        "Если игра запущена от администратора - запускайте KeyPresser так же,\n"
        "иначе Windows не пропустит нажатия (run_admin.bat).",

    "diag.button": "Диагностика (через 3 с)",
    "diag.wait": "Переключитесь в окно игры - собираю диагностику через 3 секунды...",
    "diag.header": "--------- диагностика ---------",
    "diag.footer": "------- конец диагностики -------",
    "diag.file": "Этот же отчёт сохранён в файл: {path}",
    "diag.self": "KeyPresser: PID {pid}, администратор: {admin}, "
                 "уровень целостности: {level}",
    "diag.fg": "Активное окно: '{title}' [класс {cls}], PID {pid}, процесс: {exe}",
    "diag.fg_integrity": "Права: процесс игры {level}, KeyPresser {own}",
    "diag.fg_higher": "У игры права ВЫШЕ, чем у KeyPresser, поэтому Windows блокирует "
                      "наши нажатия. Так и бывает, когда Steam запущен от администратора: "
                      "игра наследует его токен.",
    "diag.fg_same": "Права игры не выше наших - на этом уровне ничего не блокируется",
    "diag.fg_unknown": "Права процесса игры прочитать не удалось (само по себе не "
                       "проблема)",
    "diag.target": "Выбранная цель: '{title}' (hwnd {hwnd})",
    "diag.target_none": "Целевое окно не выбрано - нажатия уходят в активное окно",
    "diag.target_is_fg": "Целевое окно активно - верно",
    "diag.target_not_fg": "Целевое окно сейчас НЕ активно",
    "diag.mode": "Режим отправки: {mode}",
    "diag.test_ok": "Тестовое нажатие (правый Shift, безобидный): SendInput принял",
    "diag.test_fail": "Тестовое нажатие: SendInput ОТКАЗАЛ -> {err}",
    "diag.verdict": "ВЫВОД: {text}",
    "diag.verdict_admin": "Windows блокирует ввод. Закройте KeyPresser и запустите его от "
                          "администратора (ПКМ по exe -> «Запуск от имени администратора» "
                          "или run_admin.bat).",
    "diag.verdict_focus": "Окно игры не было активным. Нажатия всегда идут в активное окно, "
                          "поэтому жмите хоткей старта (F6), находясь в игре, либо "
                          "переключите режим на «Активировать окно и жать».",
    "diag.verdict_ok": "Путь ввода работает. Если игра всё равно не реагирует: поднимите "
                       "«Удерж., мс» до 80-120, проверьте, что игра ждёт именно эту "
                       "клавишу, а если ничего не помогает - игра фильтрует синтетический "
                       "ввод (античит).",
    "selftest.button": "Проверка отправки",
    "selftest.title": "Проверка отправки",
    "selftest.hint": "Последовательность сейчас отправляется в это окно.\n"
                     "Всё, что доходит, показано ниже.",
    "selftest.got": "Дошло ({n}): {list}",
    "selftest.none": "НЕ дошло НИЧЕГО - нажатия не доставляются даже в наше собственное "
                     "окно. Запустите диагностику.",
    "selftest.sending": "отправляю: {key}",
    "selftest.done": "готово",
    "selftest.close": "Закрыть",
    "selftest.no_steps": "Сначала добавьте хотя бы один шаг.",
    "err.send.title": "Ввод заблокирован",
    "inst.title": "KeyPresser уже запущен",
    "inst.blocked": "KeyPresser уже запущен.\n\nВторая копия не разрешена: глобальные "
                    "хоткеи достались бы первой. Открываю уже запущенное окно.",
    "target.admin_mark": "АДМИН",
    "admin.ask_title": "Нужны права администратора",
    "admin.ask": "Окно «{title}» работает с правами администратора ({level}), а "
                 "KeyPresser -- с обычными ({own}).\n\nWindows будет отбрасывать все "
                 "нажатия, которые KeyPresser отправит в это окно.\n\nПерезапустить "
                 "KeyPresser от администратора? Текущая последовательность и настройки "
                 "сохранятся.",
    "admin.restarting": "Перезапускаюсь от администратора...",
    "admin.declined": "Оставляем как есть: нажатия в «{title}» будут блокироваться "
                      "Windows, пока KeyPresser не запущен от администратора.",
    "admin.failed": "Не удалось перезапуститься от администратора ({err}).",
    "admin.blocked_start": "Целевое окно работает от администратора, а KeyPresser нет -- "
                           "Windows заблокирует нажатия. Перезапустите от администратора.",

    "eng.no_steps": "В последовательности нет активных шагов.",
    "eng.hold_hint": "Внимание: удержание {ms} мс - мало. Игры на Unity/Unreal опрашивают клавиатуру раз в кадр и могут проглотить тап короче ~50 мс, попробуйте 80-120 мс.",
    "eng.step_bad": "Ошибка в шаге '{key}': {err}",
    "eng.window_not_found": "Окно '{title}' не найдено.",
    "eng.post_needs_window": "Режим PostMessage требует выбранного окна.",
    "eng.countdown": "Старт через {sec} с",
    "eng.started": "Запуск.",
    "eng.cycle": "Цикл {i}/{n}",
    "eng.done": "Готово: выполнено циклов - {n}.",
    "eng.stopped": "Остановлено.",
    "eng.paused": "Пауза.",
    "eng.resumed": "Продолжаем.",
    "eng.window_inactive": "Окно игры не активно - ждём (нажатия не отправляются).",
    "eng.window_closed": "Целевое окно закрылось.",
    "eng.window_active": "Окно снова активно - продолжаем.",
    "eng.step_failed": "Шаг {n} ({key}): {err}",

    "send.rejected": "SendInput отклонён (код {code}). Если игра запущена от имени "
                     "администратора, KeyPresser тоже нужно запустить от администратора.",

    "keys.unknown": "неизвестная клавиша: {name}",
    "keys.not_modifier": "'{name}' нельзя использовать как модификатор",
    "keys.empty": "клавиша не задана",
    "keys.bad_code": "не удалось разобрать код: {spec}",
    "keys.range": "код должен быть в диапазоне 1..255",
    "mouse.left": "ЛКМ",
    "mouse.right": "ПКМ",
    "mouse.middle": "СКМ",
}

CATALOG = {"en": EN, "ru": RU}


def set_language(code: str) -> str:
    global _current
    _current = code if code in CATALOG else DEFAULT_LANGUAGE
    return _current


def language() -> str:
    return _current


def t(key: str, /, **fmt) -> str:
    """Ключ -- строго позиционный: иначе t("...", key=...) конфликтует с ним самим."""
    text = CATALOG.get(_current, EN).get(key) or EN.get(key) or key
    if fmt:
        try:
            return text.format(**fmt)
        except (KeyError, IndexError):
            return text
    return text
