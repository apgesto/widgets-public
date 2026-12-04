#!/usr/bin/env python3
"""Builds the Daykit site pages: daykit/index.html, daykit/es/, daykit/ru/,
sitemap.xml and llms.txt.

Run from the repository root:  python3 _daykit_src/build.py
Jekyll ignores folders that start with "_", so this script is not published.
Edit the texts below, run the script and commit the generated files.
"""
import calendar
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://apgesto.github.io/widgets-public"
SITE = f"{BASE}/daykit/"
STORE_ID = "9N6Z19N4GTWP"
STORE = f"https://apps.microsoft.com/detail/{STORE_ID}"
EMAIL = "appfine@outlook.com"
UPDATED = "2026-12-04"
# Search engine verification tokens (content of the meta tag that Google Search
# Console or Bing Webmaster Tools gives). Empty: no tag is written.
GOOGLE_SITE_VERIFICATION = ""
BING_SITE_VERIFICATION = ""

LANGS = {
    "en": {
        "path": "",
        "locale": "en_US",
        "hl": "en-US",
        "name": "English",
        "title": "To-do list and habit tracker widgets for Windows 11 | Daykit",
        "description": "Free to-do widget and habit tracker widget for the Windows 11 Widgets board. Add tasks, check them off and mark today's habits with Win+W. No account, works offline.",
        "og_title": "Daykit: to-do and habit tracker widgets for Windows 11",
        "skip": "Skip to content",
        "h1": "To-do list and habit tracker widgets for Windows 11",
        "lead": "Daykit puts your daily habits and your to-do list on the Windows 11 Widgets board. Press <kbd>Win</kbd>+<kbd>W</kbd>, mark today's habits, check off a task and get back to work without opening another app.",
        "store_small": "Get it from",
        "store_big": "Microsoft Store",
        "price": "Free · Windows 11",
        "facts": ["No account", "Works offline", "Data stays on your PC", "Light and dark theme"],
        "board": "Widgets",
        "board_alt": "Illustration of the Daykit Habits and To-do widgets on the Windows 11 Widgets board",
        "habits": "Habits",
        "todo": "To-do",
        "new_habit": "New habit…",
        "new_task": "New task…",
        "habit_rows": [("Drink water", "xxxxxxx", True), ("Morning walk", "xxxxxxo", False), ("Read", "xxoxxxx", True), ("Stretch", "x--x-x-", False)],
        "task_rows": [("Buy groceries", False), ("Book flights for June", False), ("Call the dentist", False), ("Finish the quarterly report", True)],
        "habits_foot": "2/3 today",
        "todo_foot": "1/4",
        "clear": "Clear completed",
        "feat_h": "Everything for the day, one keypress away",
        "feat_intro": "A to-do widget for your tasks and a habit tracker widget for the Windows 11 Widgets board, plus an app window with the same data. Pick small, medium or large size for each widget.",
        "features": [
            ("Habits at a glance", "Each habit shows its last seven days. Click a habit to mark today."),
            ("Your schedule", "Plan a habit for every day, weekdays only or the days you choose."),
            ("Evening reminder", "An optional reminder lists the habits still waiting for today, with a Done button."),
            ("Quick to-do list", "Type a task right in the widget and press Enter. Click to check it off, clear all completed tasks in one click."),
            ("Calendar and statistics", "The app window shows a month calendar, current and best streak and the last 30 days for every habit."),
            ("Always in sync", "Changes in a widget appear in the app window and back again automatically."),
        ],
        "win_h": "Your progress in the app window",
        "win_p": "Open Daykit from the Start menu to see the same habits and tasks in a larger view. Every habit has a month calendar where you can mark or unmark a past day.",
        "win_ticks": ["Current streak, best streak and the last 30 days", "A month calendar for each habit", "Light and dark theme that follows Windows"],
        "win_alt": "Illustration of a habit page in the Daykit app window with streaks and a month calendar",
        "win_habit": "Read",
        "every_day": "Every day",
        "stat_labels": ["Current streak", "Best streak", "Last 30 days"],
        "month": "November 2026",
        "first_weekday": 6,
        "weekdays": ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"],
        "steps_h": "How to add a Daykit widget",
        "steps": [
            "Install Daykit from the Microsoft Store.",
            "Press <kbd>Win</kbd>+<kbd>W</kbd> to open the Widgets board and select <b>+</b>.",
            "Choose <b>Daykit</b>, then <b>Habits</b> or <b>To-do</b>, and pin the widget.",
        ],
        "privacy_h": "Your data stays on your PC",
        "privacy_p": "Daykit needs no account and no internet connection. Your tasks and habits are stored only on your computer. The app does not collect, send or share personal information.",
        "privacy_link": "Read the privacy policy",
        "faq_h": "Questions and answers",
        "faq": [
            ("How do I add a to-do widget to Windows 11?", "Install Daykit from the Microsoft Store, press Win+W to open the Widgets board, select + and choose Daykit, then To-do. The Habits widget is added the same way."),
            ("Is there a habit tracker widget for Windows 11?", "Yes. Daykit's Habits widget shows each habit with its last seven days on the Windows 11 Widgets board. Click a habit to mark today."),
            ("Is Daykit free?", "Yes. Daykit is free in the Microsoft Store, and the To-do and Habits widgets will stay free."),
            ("Which Windows versions does Daykit support?", "Windows 11. Daykit's widgets live on the Windows 11 Widgets board, which you open with Win+W or the widgets button on the taskbar."),
            ("Do I need an account or an internet connection?", "No. Daykit works offline and does not ask you to sign in. Your tasks and habits are stored only on your PC."),
            ("Can I plan a habit only for some days of the week?", "Yes. A habit can be planned for every day, for weekdays or for the days you choose. Days that are not planned do not break your streak."),
            ("Can I add a task without opening the app?", "Yes. Type the task in the To-do widget and press Enter. You can check off tasks and clear completed ones right in the widget."),
            ("Which languages does Daykit support?", "English, Spanish, Russian, German, French, Italian, Portuguese (Brazil), Polish, Turkish, Ukrainian, Japanese, Korean and Chinese (Simplified)."),
        ],
        "footer_desc": "Daykit is a Windows 11 app with habit tracker and to-do list widgets by Appfine.",
        "privacy": "Privacy policy",
        "notices": "Third-party notices",
        "contact": "Contact",
        "store_link": "Daykit in the Microsoft Store",
    },
    "es": {
        "path": "es/",
        "locale": "es_ES",
        "hl": "es-ES",
        "name": "Español",
        "title": "Widgets de lista de tareas y hábitos para Windows 11 | Daykit",
        "description": "Widget de tareas y widget de seguimiento de hábitos gratuitos para el panel de widgets de Windows 11. Marca tus hábitos y tareas con Win+W. Sin cuenta, sin conexión, tus datos se quedan en tu PC.",
        "og_title": "Daykit: widgets de tareas y hábitos para Windows 11",
        "skip": "Ir al contenido",
        "h1": "Widgets de lista de tareas y hábitos para Windows 11",
        "lead": "Daykit lleva tus hábitos diarios y tu lista de tareas al panel de widgets de Windows 11. Pulsa <kbd>Win</kbd>+<kbd>W</kbd>, marca los hábitos de hoy, completa una tarea y vuelve al trabajo sin abrir otra aplicación.",
        "store_small": "Descárgalo en",
        "store_big": "Microsoft Store",
        "price": "Gratis · Windows 11",
        "facts": ["Sin cuenta", "Funciona sin conexión", "Tus datos en tu PC", "Tema claro y oscuro"],
        "board": "Widgets",
        "board_alt": "Ilustración de los widgets Hábitos y Tareas de Daykit en el panel de widgets de Windows 11",
        "habits": "Hábitos",
        "todo": "Tareas",
        "new_habit": "Nuevo hábito…",
        "new_task": "Nueva tarea…",
        "habit_rows": [("Beber agua", "xxxxxxx", True), ("Paseo matutino", "xxxxxxo", False), ("Leer", "xxoxxxx", True), ("Estiramientos", "x--x-x-", False)],
        "task_rows": [("Hacer la compra", False), ("Reservar vuelos para junio", False), ("Llamar al dentista", False), ("Terminar el informe trimestral", True)],
        "habits_foot": "2/3 hoy",
        "todo_foot": "1/4",
        "clear": "Borrar completadas",
        "feat_h": "Todo tu día, a una tecla de distancia",
        "feat_intro": "Un widget de tareas y un widget de seguimiento de hábitos para el panel de widgets de Windows 11, y una ventana de la aplicación con los mismos datos. Cada widget tiene tamaño pequeño, mediano y grande.",
        "features": [
            ("Hábitos de un vistazo", "Cada hábito muestra sus últimos siete días. Haz clic en un hábito para marcar el día de hoy."),
            ("Tu propio horario", "Planifica un hábito para todos los días, solo para los días laborables o para los días que elijas."),
            ("Recordatorio por la tarde", "Un recordatorio opcional enumera los hábitos que aún quedan por hacer hoy, con un botón Hecho."),
            ("Lista de tareas rápida", "Escribe una tarea en el widget y pulsa Intro. Márcala con un clic y borra las completadas con otro."),
            ("Calendario y estadísticas", "La ventana de la aplicación muestra un calendario mensual, la racha actual, la mejor racha y los últimos 30 días de cada hábito."),
            ("Siempre sincronizado", "Los cambios en un widget aparecen en la ventana de la aplicación y viceversa, automáticamente."),
        ],
        "win_h": "Tu progreso en la ventana de la aplicación",
        "win_p": "Abre Daykit desde el menú Inicio para ver los mismos hábitos y tareas en grande. Cada hábito tiene un calendario mensual donde puedes marcar o desmarcar un día pasado.",
        "win_ticks": ["Racha actual, mejor racha y últimos 30 días", "Calendario mensual para cada hábito", "Tema claro y oscuro, como en Windows"],
        "win_alt": "Ilustración de la página de un hábito en la ventana de Daykit con rachas y un calendario mensual",
        "win_habit": "Leer",
        "every_day": "Todos los días",
        "stat_labels": ["Racha actual", "Mejor racha", "Últimos 30 días"],
        "month": "Noviembre de 2026",
        "first_weekday": 0,
        "weekdays": ["Lu", "Ma", "Mi", "Ju", "Vi", "Sá", "Do"],
        "steps_h": "Cómo añadir un widget de Daykit",
        "steps": [
            "Instala Daykit desde Microsoft Store.",
            "Pulsa <kbd>Win</kbd>+<kbd>W</kbd> para abrir el panel de widgets y selecciona <b>+</b>.",
            "Elige <b>Daykit</b> y luego <b>Hábitos</b> o <b>Tareas</b>, y ancla el widget.",
        ],
        "privacy_h": "Tus datos se quedan en tu PC",
        "privacy_p": "Daykit no necesita cuenta ni conexión a internet. Tus tareas y hábitos se guardan solo en tu equipo. La aplicación no recopila, envía ni comparte información personal.",
        "privacy_link": "Leer la política de privacidad (en inglés)",
        "faq_h": "Preguntas frecuentes",
        "faq": [
            ("¿Cómo añado un widget de tareas en Windows 11?", "Instala Daykit desde Microsoft Store, pulsa Win+W para abrir el panel de widgets, selecciona + y elige Daykit y luego Tareas. El widget Hábitos se añade de la misma forma."),
            ("¿Hay un widget de seguimiento de hábitos para Windows 11?", "Sí. El widget Hábitos de Daykit muestra cada hábito con sus últimos siete días en el panel de widgets de Windows 11. Haz clic en un hábito para marcar el día de hoy."),
            ("¿Daykit es gratis?", "Sí. Daykit es gratis en Microsoft Store, y los widgets Tareas y Hábitos seguirán siendo gratuitos."),
            ("¿Qué versiones de Windows admite Daykit?", "Windows 11. Los widgets de Daykit están en el panel de widgets de Windows 11, que se abre con Win+W o con el botón de widgets de la barra de tareas."),
            ("¿Necesito una cuenta o conexión a internet?", "No. Daykit funciona sin conexión y no pide iniciar sesión. Tus tareas y hábitos se guardan solo en tu PC."),
            ("¿Puedo planificar un hábito solo para algunos días de la semana?", "Sí. Un hábito se puede planificar para todos los días, para los días laborables o para los días que elijas. Los días no planificados no rompen tu racha."),
            ("¿Puedo añadir una tarea sin abrir la aplicación?", "Sí. Escribe la tarea en el widget Tareas y pulsa Intro. También puedes marcar tareas y borrar las completadas desde el widget."),
            ("¿En qué idiomas está Daykit?", "Español, inglés, ruso, alemán, francés, italiano, portugués (Brasil), polaco, turco, ucraniano, japonés, coreano y chino (simplificado)."),
        ],
        "footer_desc": "Daykit es una aplicación para Windows 11 con widgets de seguimiento de hábitos y lista de tareas, de Appfine.",
        "privacy": "Política de privacidad",
        "notices": "Avisos de terceros",
        "contact": "Contacto",
        "store_link": "Daykit en Microsoft Store",
    },
    "ru": {
        "path": "ru/",
        "locale": "ru_RU",
        "hl": "ru-RU",
        "name": "Русский",
        "title": "Виджеты списка дел и привычек для Windows 11 | Daykit",
        "description": "Бесплатный виджет задач и виджет трекера привычек для доски виджетов Windows 11. Отмечайте привычки и задачи по Win+W. Без учётной записи и интернета, данные хранятся на вашем компьютере.",
        "og_title": "Daykit: виджеты списка дел и привычек для Windows 11",
        "skip": "Перейти к содержанию",
        "h1": "Виджеты списка дел и трекера привычек для Windows 11",
        "lead": "Daykit выводит ежедневные привычки и список дел на доску виджетов Windows 11. Нажмите <kbd>Win</kbd>+<kbd>W</kbd>, отметьте сегодняшние привычки и сделанную задачу и возвращайтесь к работе, не открывая другое приложение.",
        "store_small": "Скачать в",
        "store_big": "Microsoft Store",
        "price": "Бесплатно · Windows 11",
        "facts": ["Без учётной записи", "Работает без интернета", "Данные на вашем ПК", "Светлая и тёмная тема"],
        "board": "Виджеты",
        "board_alt": "Иллюстрация виджетов Daykit «Привычки» и «Задачи» на доске виджетов Windows 11",
        "habits": "Привычки",
        "todo": "Задачи",
        "new_habit": "Новая привычка…",
        "new_task": "Новая задача…",
        "habit_rows": [("Пить воду", "xxxxxxx", True), ("Утренняя прогулка", "xxxxxxo", False), ("Читать", "xxoxxxx", True), ("Растяжка", "x--x-x-", False)],
        "task_rows": [("Купить продукты", False), ("Забронировать билеты на июнь", False), ("Записаться к стоматологу", False), ("Доделать квартальный отчёт", True)],
        "habits_foot": "2/3 сегодня",
        "todo_foot": "1/4",
        "clear": "Очистить выполненные",
        "feat_h": "Всё на день — по одному нажатию",
        "feat_intro": "Виджет задач и виджет трекера привычек для доски виджетов Windows 11 и окно приложения с теми же данными. У каждого виджета есть маленький, средний и большой размер.",
        "features": [
            ("Привычки с первого взгляда", "Для каждой привычки видны последние семь дней. Кликните по привычке, чтобы отметить сегодняшний день."),
            ("Своё расписание", "Привычку можно планировать на каждый день, только на будни или на выбранные дни."),
            ("Вечернее напоминание", "Напоминание, если его включить, перечислит привычки, которые ещё ждут отметки сегодня, с кнопкой «Готово»."),
            ("Быстрый список дел", "Введите задачу прямо в виджете и нажмите Enter. Отмечайте сделанное кликом и очищайте выполненные одной кнопкой."),
            ("Календарь и статистика", "В окне приложения для каждой привычки — календарь месяца, текущая серия, рекорд и итог за 30 дней."),
            ("Всегда одни и те же данные", "Изменения в виджете сразу видны в окне приложения, и наоборот."),
        ],
        "win_h": "Прогресс в окне приложения",
        "win_p": "Откройте Daykit из меню «Пуск», чтобы увидеть те же привычки и задачи на большом экране. У каждой привычки есть календарь месяца, где можно отметить или снять отметку с прошедшего дня.",
        "win_ticks": ["Текущая серия, рекорд и итог за 30 дней", "Календарь месяца для каждой привычки", "Светлая и тёмная тема, как в Windows"],
        "win_alt": "Иллюстрация страницы привычки в окне Daykit с сериями и календарём месяца",
        "win_habit": "Читать",
        "every_day": "Каждый день",
        "stat_labels": ["Текущая серия", "Рекорд", "За 30 дней"],
        "month": "Ноябрь 2026",
        "first_weekday": 0,
        "weekdays": ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"],
        "steps_h": "Как добавить виджет Daykit",
        "steps": [
            "Установите Daykit из Microsoft Store.",
            "Нажмите <kbd>Win</kbd>+<kbd>W</kbd>, чтобы открыть доску виджетов, и выберите <b>+</b>.",
            "Выберите <b>Daykit</b>, затем <b>Привычки</b> или <b>Задачи</b> и закрепите виджет.",
        ],
        "privacy_h": "Данные остаются на вашем компьютере",
        "privacy_p": "Daykit не требует учётной записи и подключения к интернету. Задачи и привычки хранятся только на вашем компьютере. Приложение не собирает, не отправляет и не передаёт личную информацию.",
        "privacy_link": "Политика конфиденциальности (на английском)",
        "faq_h": "Вопросы и ответы",
        "faq": [
            ("Как добавить виджет списка дел в Windows 11?", "Установите Daykit из Microsoft Store, нажмите Win+W, чтобы открыть доску виджетов, выберите «+», затем Daykit и «Задачи». Виджет «Привычки» добавляется так же."),
            ("Есть ли виджет трекера привычек для Windows 11?", "Да. Виджет «Привычки» в Daykit показывает на доске виджетов Windows 11 каждую привычку и её последние семь дней. Кликните по привычке, чтобы отметить сегодняшний день."),
            ("Daykit бесплатный?", "Да. Daykit бесплатен в Microsoft Store, а виджеты «Задачи» и «Привычки» останутся бесплатными."),
            ("Какие версии Windows поддерживаются?", "Windows 11. Виджеты Daykit находятся на доске виджетов Windows 11, которая открывается по Win+W или кнопкой виджетов на панели задач."),
            ("Нужны ли учётная запись или интернет?", "Нет. Daykit работает без интернета и не просит войти в аккаунт. Задачи и привычки хранятся только на вашем компьютере."),
            ("Можно ли планировать привычку только на некоторые дни недели?", "Да. Привычку можно планировать на каждый день, на будни или на выбранные дни. Незапланированные дни не прерывают серию."),
            ("Можно ли добавить задачу, не открывая приложение?", "Да. Введите задачу в виджете «Задачи» и нажмите Enter. Отмечать и очищать выполненные задачи тоже можно прямо в виджете."),
            ("На каких языках работает Daykit?", "Русский, английский, испанский, украинский, немецкий, французский, итальянский, португальский (Бразилия), польский, турецкий, японский, корейский и китайский (упрощённый)."),
        ],
        "footer_desc": "Daykit — приложение для Windows 11 с виджетами трекера привычек и списка дел от Appfine.",
        "privacy": "Политика конфиденциальности",
        "notices": "Уведомления о сторонних компонентах",
        "contact": "Связаться",
        "store_link": "Daykit в Microsoft Store",
    },
}

FEATURE_ICONS = ["7", "✓", "☾", "+", "%", "⇄"]

STORE_SVG = (
    '<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true">'
    '<path d="M8 8V6.5a5 5 0 0 1 10 0V8" fill="none" stroke="#fff" stroke-width="1.8"/>'
    '<rect x="3" y="8" width="20" height="15" rx="2.5" fill="#fff"/>'
    '<rect x="8" y="11.5" width="4.4" height="4.4" fill="#f25022"/><rect x="13.6" y="11.5" width="4.4" height="4.4" fill="#7fba00"/>'
    '<rect x="8" y="17.1" width="4.4" height="4.4" fill="#00a4ef"/><rect x="13.6" y="17.1" width="4.4" height="4.4" fill="#ffb900"/>'
    "</svg>"
)


def verification():
    tags = ""
    if GOOGLE_SITE_VERIFICATION:
        tags += f'\n  <meta name="google-site-verification" content="{esc(GOOGLE_SITE_VERIFICATION)}">'
    if BING_SITE_VERIFICATION:
        tags += f'\n  <meta name="msvalidate.01" content="{esc(BING_SITE_VERIFICATION)}">'
    return tags


def url(lang):
    return SITE + LANGS[lang]["path"]


def store_url(lang):
    return f"{STORE}?hl={LANGS[lang]['hl']}"


def esc(s):
    return html.escape(s, quote=True)


def plain(s):
    """Text without the inline markup used in a few strings."""
    for tag in ("<kbd>", "</kbd>", "<b>", "</b>"):
        s = s.replace(tag, "")
    return s


def days_html(pattern):
    cells = {"x": "<s></s>", "o": "<u></u>", "-": "<q></q>"}
    return '<span class="days">' + "".join(cells[c] for c in pattern) + "</span>"


def board(t):
    habits = "".join(
        f'<li><span class="cb{" on" if on else ""}"></span>'
        f'<span class="t">{esc(n)}</span>{days_html(p)}</li>'
        for n, p, on in t["habit_rows"]
    )
    tasks = "".join(
        f'<li class="{"done" if on else ""}"><span class="cb{" on" if on else ""}"></span>'
        f'<span class="t">{esc(n)}</span></li>'
        for n, on in t["task_rows"]
    )
    return f"""<div class="board" role="img" aria-label="{esc(t['board_alt'])}">
        <div class="board-title" aria-hidden="true"><span>{esc(t['board'])}</span><span>+</span></div>
        <div class="w" aria-hidden="true">
          <div class="w-head"><i class="round"></i>{esc(t['habits'])}<em>···</em></div>
          <div class="w-add"><span>{esc(t['new_habit'])}</span><b>+</b></div>
          <ul>{habits}</ul>
          <div class="w-foot"><span>{esc(t['habits_foot'])}</span><span></span></div>
        </div>
        <div class="w" aria-hidden="true">
          <div class="w-head"><i></i>{esc(t['todo'])}<em>···</em></div>
          <div class="w-add"><span>{esc(t['new_task'])}</span><b>+</b></div>
          <ul>{tasks}</ul>
          <div class="w-foot"><span>{esc(t['todo_foot'])}</span><span>{esc(t['clear'])}</span></div>
        </div>
      </div>"""


def window(t):
    missed = {4, 9, 16}
    cal = calendar.Calendar(firstweekday=t["first_weekday"])
    cells = []
    for d in cal.itermonthdays(2026, 11):
        if d == 0:
            cells.append("<span></span>")
        elif d <= 28 and d not in missed:
            cells.append(f'<span class="d">{d}</span>')
        elif d > 29:
            cells.append(f'<span class="f">{d}</span>')
        else:
            cells.append(f"<span>{d}</span>")
    order = t["weekdays"]
    if t["first_weekday"] == 6:
        order = order[6:] + order[:6]
    heads = "".join(f"<b>{w}</b>" for w in order)
    stats = "".join(f"<div><b>{v}</b><small>{esc(l)}</small></div>" for v, l in zip(["12", "18", "87%"], t["stat_labels"]))
    return f"""<div class="win" role="img" aria-label="{esc(t['win_alt'])}">
          <div class="win-bar" aria-hidden="true"><i></i>Daykit<em>–▢✕</em></div>
          <div class="win-body" aria-hidden="true">
            <p class="crumb"><span>{esc(t['habits'])} ›</span> {esc(t['win_habit'])}</p>
            <p class="sub">{esc(t['every_day'])}</p>
            <div class="stats">{stats}</div>
            <div class="cal"><div class="cal-h">{esc(t['month'])}</div><div class="cal-g">{heads}{''.join(cells)}</div></div>
          </div>
        </div>"""


def json_ld(lang):
    t = LANGS[lang]
    app = {
        "@type": "SoftwareApplication",
        "@id": SITE + "#app",
        "name": "Daykit",
        "url": url(lang),
        "description": t["description"],
        "applicationCategory": "UtilitiesApplication",
        "applicationSubCategory": "Habit tracker and to-do list widgets",
        "operatingSystem": "Windows 11",
        "softwareRequirements": "Windows 11 (version 21H2, build 22000, or later) with the Widgets board",
        "inLanguage": ["en", "es", "ru", "de", "fr", "it", "pt-BR", "pl", "tr", "uk", "ja", "ko", "zh-Hans"],
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": store_url(lang)},
        "downloadUrl": store_url(lang),
        "installUrl": store_url(lang),
        "image": SITE + "assets/daykit-icon.png",
        "screenshot": SITE + f"assets/og-{lang}.png",
        "featureList": [f[0] + ": " + f[1] for f in t["features"]],
        "publisher": {"@id": BASE + "/#appfine"},
        "author": {"@id": BASE + "/#appfine"},
        "sameAs": [STORE],
    }
    org = {"@type": "Organization", "@id": BASE + "/#appfine", "name": "Appfine", "email": EMAIL, "url": BASE + "/"}
    page = {
        "@type": "WebPage",
        "@id": url(lang) + "#page",
        "url": url(lang),
        "name": t["title"],
        "inLanguage": lang,
        "about": {"@id": SITE + "#app"},
        "dateModified": UPDATED,
    }
    faq = {
        "@type": "FAQPage",
        "@id": url(lang) + "#faq",
        "inLanguage": lang,
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]
        ],
    }
    data = {"@context": "https://schema.org", "@graph": [app, org, page, faq]}
    return json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")


def page(lang):
    t = LANGS[lang]
    rel = "../" if t["path"] else ""
    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{l}" href="{url(l)}">' for l in LANGS
    ) + f'\n  <link rel="alternate" hreflang="x-default" href="{url("en")}">'
    og_alt = "\n".join(
        f'  <meta property="og:locale:alternate" content="{LANGS[l]["locale"]}">' for l in LANGS if l != lang
    )
    langs = "".join(
        f'<li><a href="{rel}{LANGS[l]["path"] or "./"}" hreflang="{l}" lang="{l}"'
        f'{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}<span class="skip"> {LANGS[l]["name"]}</span></a></li>'
        for l in LANGS
    )
    facts = "".join(f"<li>{esc(f)}</li>" for f in t["facts"])
    features = "".join(
        f'<div class="card"><div class="ico" aria-hidden="true">{i}</div><h3>{esc(h)}</h3><p>{esc(p)}</p></div>'
        for i, (h, p) in zip(FEATURE_ICONS, t["features"])
    )
    ticks = "".join(f"<li>{esc(x)}</li>" for x in t["win_ticks"])
    steps = "".join(f"<li>{s}</li>" for s in t["steps"])
    faq = "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in t["faq"]
    )
    store_btn = (
        f'<a class="store" href="{store_url(lang)}">{STORE_SVG}'
        f'<span><small>{esc(t["store_small"])}</small><b>{esc(t["store_big"])}</b></span></a>'
    )
    privacy_url = f"{rel}privacy-policy/"
    notices_url = f"{rel}third-party-notices/"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(t['title'])}</title>
  <meta name="description" content="{esc(t['description'])}">
  <link rel="canonical" href="{url(lang)}">
{alternates}
  <meta name="theme-color" content="#9a4a1f">
  <meta name="msapplication-TileColor" content="#ef6a4c">
  <meta name="ms-store-app-id" content="{STORE_ID}">{verification()}
  <link rel="icon" type="image/png" sizes="32x32" href="{rel}assets/favicon-32.png">
  <link rel="apple-touch-icon" href="{rel}assets/apple-touch-icon.png">
  <link rel="stylesheet" href="{rel}assets/site.css">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Daykit">
  <meta property="og:title" content="{esc(t['og_title'])}">
  <meta property="og:description" content="{esc(t['description'])}">
  <meta property="og:url" content="{url(lang)}">
  <meta property="og:image" content="{SITE}assets/og-{lang}.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(t['board_alt'])}">
  <meta property="og:locale" content="{t['locale']}">
{og_alt}
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">
{json_ld(lang)}
  </script>
</head>
<body>
  <a class="skip" href="#main">{esc(t['skip'])}</a>
  <header class="top">
    <div class="wrap">
      <a class="brand" href="{rel or './'}"><img src="{rel}assets/daykit-icon-64.png" width="32" height="32" alt="">Daykit</a>
      <nav aria-label="Language"><ul class="langs">{langs}</ul></nav>
    </div>
  </header>
  <main id="main">
    <div class="hero">
      <div class="wrap">
        <div>
          <h1>{esc(t['h1'])}</h1>
          <p class="lead">{t['lead']}</p>
          <div class="cta">{store_btn}<span class="price">{esc(t['price'])}</span></div>
          <ul class="facts">{facts}</ul>
        </div>
        {board(t)}
      </div>
    </div>

    <section class="alt" aria-labelledby="features">
      <div class="wrap">
        <h2 id="features">{esc(t['feat_h'])}</h2>
        <p class="intro">{esc(t['feat_intro'])}</p>
        <div class="grid">{features}</div>
      </div>
    </section>

    <section aria-labelledby="window">
      <div class="wrap split">
        <div>
          <h2 id="window">{esc(t['win_h'])}</h2>
          <p class="intro">{esc(t['win_p'])}</p>
          <ul class="ticks">{ticks}</ul>
        </div>
        {window(t)}
      </div>
    </section>

    <section class="alt" aria-labelledby="add">
      <div class="wrap">
        <h2 id="add">{esc(t['steps_h'])}</h2>
        <ol class="steps">{steps}</ol>
        <div class="cta">{store_btn}</div>
      </div>
    </section>

    <section aria-labelledby="privacy">
      <div class="wrap">
        <h2 id="privacy">{esc(t['privacy_h'])}</h2>
        <p class="intro">{esc(t['privacy_p'])}</p>
        <p><a href="{privacy_url}">{esc(t['privacy_link'])}</a></p>
      </div>
    </section>

    <section class="alt" aria-labelledby="faq">
      <div class="wrap">
        <h2 id="faq">{esc(t['faq_h'])}</h2>
        <div class="faq">{faq}</div>
      </div>
    </section>
  </main>
  <footer>
    <div class="wrap">
      <p>{esc(t['footer_desc'])}</p>
      <ul>
        <li><a href="{store_url(lang)}">{esc(t['store_link'])}</a></li>
        <li><a href="{privacy_url}">{esc(t['privacy'])}</a></li>
        <li><a href="{notices_url}">{esc(t['notices'])}</a></li>
        <li><a href="mailto:{EMAIL}">{esc(t['contact'])}: {EMAIL}</a></li>
      </ul>
      <p>© 2026 Appfine</p>
    </div>
  </footer>
</body>
</html>
"""


def sitemap():
    alts = "".join(
        f'\n      <xhtml:link rel="alternate" hreflang="{l}" href="{url(l)}"/>' for l in LANGS
    ) + f'\n      <xhtml:link rel="alternate" hreflang="x-default" href="{url("en")}"/>'
    entries = "".join(
        f"\n  <url>\n    <loc>{url(l)}</loc>\n    <lastmod>{UPDATED}</lastmod>{alts}\n  </url>" for l in LANGS
    )
    others = "".join(
        f"\n  <url>\n    <loc>{SITE}{p}</loc>\n  </url>" for p in ("privacy-policy/", "third-party-notices/")
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        f"{entries}{others}\n</urlset>\n"
    )


def llms():
    t = LANGS["en"]
    feats = "\n".join(f"- {h}: {p}" for h, p in t["features"])
    faq = "\n\n".join(f"### {q}\n\n{a}" for q, a in t["faq"])
    steps = "\n".join(f"{i}. {plain(s)}" for i, s in enumerate(t["steps"], 1))
    return f"""# Daykit

> Daykit is a free Windows 11 app by Appfine with two widgets for the Windows 11 Widgets board (Win+W): a habit tracker (Habits) and a to-do list (To-do). It needs no account, works offline and keeps all data on the user's PC. Get it from the Microsoft Store: {STORE}

- Platform: Windows 11 (build 22000 or later), widgets on the Windows 11 Widgets board, plus an app window
- Price: free in the Microsoft Store (Store ID {STORE_ID})
- Publisher: Appfine, {EMAIL}
- Privacy: no account, no data collection, no internet connection needed
- App languages: English, Spanish, Russian, German, French, Italian, Portuguese (Brazil), Polish, Turkish, Ukrainian, Japanese, Korean, Chinese (Simplified)

## Features

{feats}

## How to add a Daykit widget

{steps}

## Pages

- [Daykit (English)]({url('en')}): product page
- [Daykit (Español)]({url('es')}): página del producto
- [Daykit (Русский)]({url('ru')}): страница продукта
- [Microsoft Store]({STORE}): download
- [Privacy policy]({SITE}privacy-policy/)
- [Third-party notices]({SITE}third-party-notices/)

## FAQ

{faq}
"""


def main():
    for lang, t in LANGS.items():
        out = ROOT / "daykit" / t["path"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (ROOT / "llms.txt").write_text(llms(), encoding="utf-8")
    print("built", ", ".join(url(l) for l in LANGS))


if __name__ == "__main__":
    main()
