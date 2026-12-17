#!/usr/bin/env python3
"""Generate the bilingual JustyBase homepages.

Creates:
  index.html      (English, default)
  pl/index.html   (Polish)

Both pages are fully self-contained and use the shared local assets in assets/
(home.css, home.js, fonts.css, fonts/, img/).

Run from the repository root:  python3 tools/build_home.py
Edit the PROJECTS data and the copy dictionaries below, never the generated HTML.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://justybase.github.io/"
GH = "https://github.com/justybase/"
LANG_CLASS = {"C#": "cs", "TypeScript": "ts", "Rust": "rs", "Python": "py", "Java": "java"}

# ---------------------------------------------------------------- icons
ICONS = {
    "arrow-right": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-up-right": '<path d="M7 17 17 7M8 7h9v9"/>',
    "arrow-up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "github": '<path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.56 0-.28-.01-1.02-.02-2-3.2.7-3.88-1.54-3.88-1.54-.52-1.33-1.28-1.68-1.28-1.68-1.04-.71.08-.7.08-.7 1.15.08 1.76 1.18 1.76 1.18 1.03 1.76 2.69 1.25 3.35.96.1-.75.4-1.25.72-1.54-2.55-.29-5.24-1.28-5.24-5.68 0-1.25.45-2.28 1.18-3.08-.12-.29-.51-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.62 1.59.23 2.76.11 3.05.73.8 1.18 1.83 1.18 3.08 0 4.41-2.69 5.38-5.26 5.67.41.35.78 1.05.78 2.12 0 1.53-.01 2.77-.01 3.15 0 .31.21.68.8.56A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5Z" fill="currentColor" stroke="none"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/>',
    "copy": '<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
}


def ico(name, cls=""):
    extra = f' class="{cls}"' if cls else ""
    return (
        f'<svg{extra} viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true">{ICONS[name]}</svg>'
    )


# ---------------------------------------------------------------- copy
COPY = {
    "pl": {
        "lang": "pl",
        "title": "JustyBase — narzędzia dla Netezza i SQL",
        "desc": "Portfolio JustyBase: środowiska SQL, rozszerzenie VS Code, sterowniki baz danych (.NET, Node.js, Python, Rust) i biblioteki arkuszy dla Netezza, Db2 i pracy z danymi.",
        "og_desc": "Środowiska SQL, sterowniki i biblioteki dla Netezza, Db2 i pracy z danymi — C#, TypeScript, Rust i Python.",
        "skip": "Przejdź do treści",
        "nav": {"apps": "Aplikacje", "libraries": "Biblioteki", "stack": "Stos", "approach": "Podejście"},
        "nav_aria": "Nawigacja główna",
        "lang_aria": "Wybór języka",
        "theme_toggle": "Przełącz motyw",
        "theme_to_light": "Włącz tryb jasny",
        "theme_to_dark": "Włącz tryb ciemny",
        "menu_open": "Otwórz menu",
        "menu_close": "Zamknij menu",
        "h1a": "Poważne narzędzia",
        "h1b": "do poważnych danych.",
        "lead": "Buduję otwarte narzędzia dla Netezza i SQL: desktopowe IDE, rozszerzenie do VS Code, natywne sterowniki baz danych i szybkie biblioteki arkuszy w .NET, TypeScripcie, Rust i Pythonie.",
        "cta1": "Zobacz projekty",
        "cta2": "GitHub",
        "stats": [("14", "projektów open source"), ("6", "języków w użyciu"), ("3", "środowiska SQL")],
        "hero_alt": "Edytor SQL JustyBase z eksploratorem schematu i wynikami zapytań w ciemnym motywie",
        "hero_cap": "JustyBase: desktopowe IDE SQL",
        "db_label": "Bazy danych",
        "sec_apps": {"num": "01", "label": "Aplikacje", "h": "Trzy środowiska, jeden sposób pracy.",
                     "lead": "Od edytora w VS Code po pełnoprawne IDE desktopowe. Każde narzędzie ma własną stronę, dokumentację i wydania."},
        "sec_libs": {"num": "02", "label": "Biblioteki i sterowniki", "h": "Zestaw narzędzi pod spodem.",
                     "lead": "Sterowniki, parsery i biblioteki formatów plików, które napędzają aplikacje i działają równie dobrze samodzielnie."},
        "sec_stack": {"num": "03", "label": "Stos", "h": "Natywnie, bez mostków.",
                      "lead": "Większość sterowników rozmawia z bazą bezpośrednio jej protokołem, bez ODBC i warstw pośrednich."},
        "sec_approach": {"num": "04", "label": "Podejście", "h": "Przejrzystość to funkcja.",
                         "lead": "Praca z danymi jest już wystarczająco złożona. Narzędzia wokół niej powinny pokazywać stan, intencję i wynik bez zgadywania: od edytora, przez sterowniki, aż po arkusze."},
        "page": "Strona produktu",
        "filters": [("all", "Wszystkie"), ("drivers", "Sterowniki"), ("spreadsheets", "Arkusze"), ("tools", "SQL i narzędzia")],
        "filter_aria": "Filtruj projekty",
        "src": "Zobacz na GitHubie",
        "copy": "Kopiuj",
        "copied": "Skopiowano",
        "lib_cta_title": "Wszystkie repozytoria",
        "lib_cta_text": "Kod, zgłoszenia i wydania w jednym miejscu.",
        "principles": [
            ("Kontekst", "Przepływy świadome schematu: podpowiedzi i diagnostyka znają twoją bazę."),
            ("Kontrola", "Jawne akcje i czytelna informacja zwrotna przy każdej operacji."),
            ("Ciągłość", "Edytor pozostaje centrum pracy, bez przeskakiwania między oknami."),
        ],
        "cta_kicker": "Otwarty kod",
        "cta_h": "Porozmawiajmy o narzędziach dla danych.",
        "cta_lead": "Wszystko tutaj jest open source. Zajrzyj do kodu, zgłoś issue albo po prostu zacznij rozmowę na GitHubie.",
        "cta_b1": "github.com/justybase",
        "cta_b2": "Zobacz projekty",
        "foot_tagline": "Otwarte narzędzia dla Netezza, SQL i arkuszy.",
        "foot_products": "Produkty",
        "foot_sections": "Sekcje",
        "foot_note": "Narzędzia dla myślących programistów.",
        "foot_top": "Do góry",
        "lb_close": "Zamknij podgląd",
        "lb_label": "Podgląd zrzutu ekranu",
    },
    "en": {
        "lang": "en",
        "title": "JustyBase — Netezza and SQL developer tools",
        "desc": "Portfolio of JustyBase: SQL IDEs, a VS Code extension, database drivers (.NET, Node.js, Python, Rust) and spreadsheet libraries for Netezza, Db2 and data workflows.",
        "og_desc": "SQL IDEs, drivers and libraries for Netezza, Db2 and data workflows — C#, TypeScript, Rust and Python.",
        "skip": "Skip to content",
        "nav": {"apps": "Applications", "libraries": "Libraries", "stack": "Stack", "approach": "Approach"},
        "nav_aria": "Main navigation",
        "lang_aria": "Language",
        "theme_toggle": "Toggle theme",
        "theme_to_light": "Switch to light mode",
        "theme_to_dark": "Switch to dark mode",
        "menu_open": "Open menu",
        "menu_close": "Close menu",
        "h1a": "Serious tools for",
        "h1b": "serious data.",
        "lead": "I build open-source tooling for Netezza and SQL: desktop IDEs, a VS Code extension, native database drivers and fast spreadsheet libraries across .NET, TypeScript, Rust and Python.",
        "cta1": "Explore projects",
        "cta2": "GitHub",
        "stats": [("14", "open-source projects"), ("6", "languages in use"), ("3", "SQL workspaces")],
        "hero_alt": "JustyBase SQL editor with schema explorer and query results in dark theme",
        "hero_cap": "JustyBase: desktop SQL IDE",
        "db_label": "Databases",
        "sec_apps": {"num": "01", "label": "Applications", "h": "Three workspaces, one way of working.",
                     "lead": "From a VS Code editor to full desktop IDEs. Every tool has its own page, documentation and releases."},
        "sec_libs": {"num": "02", "label": "Libraries & drivers", "h": "The toolkit underneath.",
                     "lead": "Drivers, parsers and file-format libraries that power the apps, and stand on their own."},
        "sec_stack": {"num": "03", "label": "Stack", "h": "Native, not bridged.",
                      "lead": "Most drivers speak the database wire protocol directly, with no ODBC and no middleware."},
        "sec_approach": {"num": "04", "label": "Approach", "h": "Clarity is a feature.",
                         "lead": "Working with data is complex enough. The tools around it should make state, intent and results obvious: from the editor, through the drivers, right down to the spreadsheets."},
        "page": "Product page",
        "filters": [("all", "All"), ("drivers", "Drivers"), ("spreadsheets", "Spreadsheets"), ("tools", "SQL & tools")],
        "filter_aria": "Filter projects",
        "src": "View on GitHub",
        "copy": "Copy",
        "copied": "Copied",
        "lib_cta_title": "All repositories",
        "lib_cta_text": "Code, issues and releases in one place.",
        "principles": [
            ("Context", "Schema-aware workflows: completion and diagnostics know your database."),
            ("Control", "Explicit actions and clear feedback on every operation."),
            ("Continuity", "The editor stays the workspace, with no jumping between windows."),
        ],
        "cta_kicker": "Open source",
        "cta_h": "Let's talk data tooling.",
        "cta_lead": "Everything here is open source. Browse the code, open an issue, or just start a conversation on GitHub.",
        "cta_b1": "github.com/justybase",
        "cta_b2": "Explore projects",
        "foot_tagline": "Open-source tools for Netezza, SQL and spreadsheets.",
        "foot_products": "Products",
        "foot_sections": "Sections",
        "foot_note": "Tools for thoughtful developers.",
        "foot_top": "Back to top",
        "lb_close": "Close preview",
        "lb_label": "Screenshot preview",
    },
}

# ---------------------------------------------------------------- content
APPS = [
    {
        "page": "vscode/", "repo": "justybase-vscode", "num": "01", "name": "JustyBase SQL Editor",
        "tag": "VS Code · Netezza-first", "img": "app-vscode.png",
        "tags": ["Netezza", "PostgreSQL", "Oracle", "Db2", "DuckDB", "AI Copilot"],
        "desc": {
            "pl": "Rozszerzenie SQL dla Visual Studio Code z wbudowanym sterownikiem Netezza, przeglądarką schematu, eksploratorem wyników, kreatorem ERD i ETL, notebookami oraz asystentem AI. Opcjonalne paczki dodają Db2, PostgreSQL, Snowflake, Oracle, MSSQL, MySQL i DuckDB.",
            "en": "Netezza-first SQL extension for Visual Studio Code with a built-in JavaScript driver, schema browser, result explorer, ERD and ETL designer, notebooks and an AI SQL assistant. Optional packs add Db2, PostgreSQL, Snowflake, Oracle, MSSQL, MySQL and DuckDB.",
        },
        "cap": {
            "pl": "Połączenia, schemat, SQL i wyniki w przestrzeni roboczej VS Code",
            "en": "Connections, schema, SQL and results in the VS Code workspace",
        },
    },
    {
        "page": "justybase/", "repo": "justybase", "num": "02", "name": "JustyBase",
        "tag": "Desktop · Avalonia", "img": "app-desktop.png",
        "tags": [".NET 10", "Avalonia", "Native AOT", "Git", "Local AI"],
        "desc": {
            "pl": "Lokalne, wieloplatformowe IDE SQL dla IBM Netezza (Windows, Linux, macOS): szybki edytor, eksplorator schematu, przepływy Git, eksport do Excela, CSV i Parquet oraz opcjonalna lokalna pomoc AI.",
            "en": "Local-first, cross-platform SQL IDE for IBM Netezza (Windows, Linux, macOS) with a fast editor, schema exploration, Git-aware workflows, data export to Excel, CSV and Parquet, and optional local AI assistance.",
        },
        "cap": {
            "pl": "Edytor SQL, eksplorator schematu i wyniki w jednym środowisku desktopowym",
            "en": "SQL editor, schema explorer and results in one desktop workspace",
        },
    },
    {
        "page": "legacy/", "repo": "JustyBase.Legacy", "num": "03", "name": "JustyBase.Legacy",
        "tag": "Windows · .NET", "img": "app-legacy.png",
        "tags": ["WinForms", ".NET 10", "Netezza", "Inno Setup"],
        "desc": {
            "pl": "Windowsowy klient SQL dla Netezza: edytor SQL, wirtualna siatka wyników, eksplorator obiektów, zadokowane preferencje, szyfrowane profile połączeń (AES-GCM) oraz wydania z instalatorem Inno Setup i bramkami jakości w CI.",
            "en": "Windows SQL client for Netezza-first authoring: SQL editor, virtual-mode result grid, object explorer, docked preferences, AES-GCM encrypted connection profiles and tagged Inno Setup releases with CI quality gates.",
        },
        "cap": {
            "pl": "Edytor SQL, siatka wyników i eksplorator bazy (ciemny motyw)",
            "en": "SQL editor, result grid and database explorer (dark theme)",
        },
    },
]

LIBS = [
    {
        "name": "JustyBase.NetezzaDriver", "repo": "NetezzaDriver", "lang": "C#", "kind": ".NET", "cat": "drivers",
        "desc": {
            "pl": "Czysty sterownik ADO.NET w C# dla IBM Netezza, bez zależności natywnych i ODBC. API sync/async, pule połączeń, introspekcja katalogu, zgodność z AOT.",
            "en": "Pure C# ADO.NET driver for IBM Netezza with no native dependencies and no ODBC. Sync/async API, pooling, catalog introspection, AOT-compatible.",
        },
    },
    {
        "name": "JustyBase.Db2", "repo": "JustyBase.Db2", "lang": "C#", "kind": ".NET", "cat": "drivers",
        "desc": {
            "pl": "Zarządzany sterownik .NET o otwartym kodzie dla IBM Db2 działający na protokole DRDA, z obsługą ADO.NET.",
            "en": "Open-source managed .NET driver for IBM Db2 over the DRDA protocol, with ADO.NET support.",
        },
    },
    {
        "name": "@justybase/netezza-driver", "repo": "justybase_netezza_node_driver", "lang": "TypeScript", "kind": "Node.js", "cat": "drivers",
        "desc": {
            "pl": "Czysty sterownik Netezza / PureData w TypeScript dla Node.js: pule połączeń, SSL i API w stylu ADO.NET (Connection / Command / Reader).",
            "en": "Pure TypeScript Netezza / PureData driver for Node.js with pooling, SSL and an ADO.NET-style Connection / Command / Reader API.",
        },
    },
    {
        "name": "nz_rust", "repo": "justybase_nz-rust", "lang": "Rust", "kind": "Rust", "cat": "drivers", "preview": True,
        "desc": {
            "pl": "Czysty klient Rust dla IBM Netezza i PureData: klient synchroniczny, asynchroniczna fasada dla Tokio, pule, anulowanie i strumieniowanie w ograniczonej pamięci.",
            "en": "Pure Rust client for IBM Netezza and PureData: sync client, Tokio-friendly async facade, pools, cancellation and bounded-memory streaming.",
        },
    },
    {
        "name": "nzpy_extended", "repo": "nzpy_extended", "lang": "Python", "kind": "Python", "cat": "drivers",
        "install": "pip install nzpy-extended",
        "desc": {
            "pl": "Wydajny sterownik Netezza dla Pythona. Fork IBM nzpy z rozszerzeniem w C (do 90× szybszy), API async, pule połączeń i strumieniowy bulk load.",
            "en": "High-performance Netezza driver for Python. Hard fork of IBM nzpy with a C extension (up to 90× faster), async API, pooling and streaming bulk load.",
        },
    },
    {
        "name": "JustyBase.UCanAccessCs", "repo": "JustyBase.UCanAccessCs", "lang": "C#", "kind": ".NET", "cat": "drivers",
        "desc": {
            "pl": "Czysty dostawca ADO.NET dla plików Microsoft Access .mdb / .accdb, bez Accessa, ODBC i ACE.",
            "en": "Pure .NET ADO.NET provider for Microsoft Access .mdb / .accdb files, with no Access, ODBC or ACE required.",
        },
    },
    {
        "name": "SpreadSheetTasks", "repo": "SpreadSheetTasks", "lang": "C#", "kind": ".NET", "cat": "spreadsheets",
        "desc": {
            "pl": "Biblioteka .NET do szybkiego odczytu i zapisu plików Excela (.xlsx, .xlsb).",
            "en": "The .NET library for fast reading and writing of Excel files (.xlsx, .xlsb).",
        },
    },
    {
        "name": "justybase_spreadsheet_rust", "repo": "justybase_spreadsheet_rust", "lang": "Rust", "kind": "Rust", "cat": "spreadsheets",
        "desc": {
            "pl": "Wydajna biblioteka Rust do strumieniowego odczytu, zapisu i aktualizacji arkuszy XLSX oraz XLSB.",
            "en": "High-performance Rust library for streaming-friendly XLSX and XLSB reading, writing and worksheet updates.",
        },
    },
    {
        "name": "@justybase/spreadsheet-tasks", "repo": "justybase_spreadsheet_tasks", "lang": "TypeScript", "kind": "Node.js", "cat": "spreadsheets",
        "desc": {
            "pl": "Wydajna biblioteka TypeScript do odczytu i zapisu XLSB / XLSX. XLSB jest wyraźnie szybszy niż XLSX.",
            "en": "High-performance TypeScript library for XLSB / XLSX read and write. XLSB is markedly faster than XLSX.",
        },
    },
    {
        "name": "xlspy", "repo": "xlspy", "lang": "Python", "kind": "Python", "cat": "spreadsheets",
        "desc": {
            "pl": "Biblioteka Pythona do wydajnego odczytu i zapisu XLSB / XLSX, z opcjonalną akceleracją w C.",
            "en": "Python library for efficient XLSB / XLSX read and write, with optional C acceleration.",
        },
    },
    {
        "name": "dbeaver-netezza-tools-plugin", "repo": "dbeaver-netezza-tools-plugin", "lang": "Java", "kind": "DBeaver", "cat": "tools",
        "desc": {
            "pl": "Rozszerzenie DBeaver: import i eksport przez schowek lub Excela, tworzenie tabel i DDL przyjazny dla Netezza.",
            "en": "DBeaver extension for clipboard / Excel import-export, table creation and Netezza-friendly DDL.",
        },
    },
]

STACK = {
    "pl": [
        ("C# / .NET", "C#", "IDE w Avalonia i WinForms, sterowniki ADO.NET, buildy Native AOT."),
        ("TypeScript / Node.js", "TS", "Rozszerzenie VS Code, czysty sterownik Netezza, odczyt i zapis XLSB/XLSX."),
        ("Rust", "RS", "Czysto rustowy klient Netezza i strumieniowa biblioteka arkuszy."),
        ("Python + C", "PY", "Fork nzpy z rozszerzeniem w C, do 90× szybszy; xlspy."),
        ("Java", "JV", "Wtyczka DBeaver: import, eksport i DDL przyjazny dla Netezza."),
        ("Bazy danych", "DB", "Netezza, Db2, PostgreSQL, Oracle, MSSQL, MySQL, DuckDB, Snowflake, Access."),
    ],
    "en": [
        ("C# / .NET", "C#", "Avalonia and WinForms IDEs, ADO.NET drivers, Native AOT builds."),
        ("TypeScript / Node.js", "TS", "VS Code extension, pure TypeScript Netezza driver, XLSB/XLSX I/O."),
        ("Rust", "RS", "Pure-Rust Netezza client and streaming spreadsheet library."),
        ("Python + C", "PY", "nzpy fork with a C extension, up to 90× faster; xlspy."),
        ("Java", "JV", "DBeaver plugin for Netezza import/export and DDL."),
        ("Databases", "DB", "Netezza, Db2, PostgreSQL, Oracle, MSSQL, MySQL, DuckDB, Snowflake, Access."),
    ],
}

DATABASES = ["Netezza", "Db2", "PostgreSQL", "Oracle", "SQL Server", "MySQL",
             "DuckDB", "Snowflake", "SQLite", "Access"]


# ---------------------------------------------------------------- fragments
def kicker(num, label, light=False, center=False):
    cls = "kicker"
    if light:
        cls += " kicker-light"
    if center:
        cls += " kicker-center"
    return (f'<p class="{cls}"><span class="kicker-num">{escape(num)}</span>'
            f'<span class="kicker-sep" aria-hidden="true">/</span>'
            f'<span>{escape(label)}</span></p>')


def app_card(a, c, lang, home, asset, wide=False):
    cap = a["cap"][lang]
    tags = "".join(f'<li>{escape(t)}</li>' for t in a["tags"])
    cls = "app-card app-card-wide" if wide else "app-card"
    return f'''
          <article class="{cls}">
            <figure class="app-media">
              <img src="{asset}assets/img/{a["img"]}" alt="{escape(cap)}" loading="lazy" decoding="async"
                   data-zoom data-caption="{escape(cap)}" tabindex="0" role="button" aria-haspopup="dialog">
            </figure>
            <div class="app-body">
              <p class="app-meta"><span class="app-num">{a["num"]}</span><span class="app-tag">{escape(a["tag"])}</span></p>
              <h3>{escape(a["name"])}</h3>
              <p class="app-desc">{escape(a["desc"][lang])}</p>
              <ul class="chips" aria-label="{escape(c["sec_apps"]["label"])}">{tags}</ul>
              <div class="app-actions">
                <a class="btn btn-sm btn-solid" href="{home}{a["page"]}">{escape(c["page"])}{ico("arrow-right", "ico-arr")}</a>
                <a class="btn btn-sm btn-ghost" href="{GH}{a["repo"]}" rel="noopener">{ico("github")}<span>GitHub</span></a>
              </div>
            </div>
          </article>'''


def lib_card(l, c, lang):
    cls = LANG_CLASS[l["lang"]]
    inst = ""
    if l.get("install"):
        cmd = l["install"]
        inst = f'''
              <div class="install-row">
                <code><span class="prompt" aria-hidden="true">$</span> {escape(cmd)}</code>
                <button class="copy-btn" type="button" data-copy="{escape(cmd)}" data-copied-label="{escape(c["copied"])}" aria-label="{escape(c["copy"])}: {escape(cmd)}" title="{escape(c["copy"])}">
                  {ico("copy", "ico-copy")}{ico("check", "ico-check")}
                </button>
              </div>'''
    preview = '<span class="lib-preview">Preview</span>' if l.get("preview") else ""
    return f'''
          <article class="lib-card" data-category="{l["cat"]}">
            <div class="lib-top">
              <span class="lang"><i class="dot dot-{cls}" aria-hidden="true"></i>{escape(l["lang"])}</span>
              <span class="lib-kind">{escape(l["kind"])}{preview}</span>
            </div>
            <h3><a href="{GH}{l["repo"]}" rel="noopener">{escape(l["name"])}</a></h3>
            <p>{escape(l["desc"][lang])}</p>{inst}
            <a class="lib-link" href="{GH}{l["repo"]}" rel="noopener"><span>{escape(c["src"])}</span>{ico("arrow-up-right", "ico-ext")}</a>
          </article>'''


def lib_cta(c):
    return f'''
          <article class="lib-card lib-cta" data-cta>
            <a class="lib-cta-link" href="{GH}" rel="noopener">
              <span class="lib-cta-icon">{ico("github")}</span>
              <span class="lib-cta-title">{escape(c["lib_cta_title"])}</span>
              <span class="lib-cta-text">{escape(c["lib_cta_text"])}</span>
              <span class="lib-cta-url">github.com/justybase{ico("arrow-up-right", "ico-ext")}</span>
            </a>
          </article>'''


def stack_cells(lang):
    out = []
    for i, (name, glyph, text) in enumerate(STACK[lang], 1):
        out.append(f'''
            <li class="stack-cell">
              <span class="stack-glyph" aria-hidden="true">{escape(glyph)}</span>
              <span class="stack-idx">{i:02d}</span>
              <h3>{escape(name)}</h3>
              <p>{escape(text)}</p>
            </li>''')
    return "".join(out)


def principles(c):
    out = []
    for i, (title, text) in enumerate(c["principles"], 1):
        out.append(f'''
            <article class="principle">
              <span class="principle-num">{i:02d}</span>
              <h3>{escape(title)}</h3>
              <p>{escape(text)}</p>
            </article>''')
    return "".join(out)


def db_items():
    return "".join(f"<li>{escape(m)}</li>" for m in DATABASES)


# ---------------------------------------------------------------- page
def render(lang):
    c = COPY[lang]
    pl = lang == "pl"
    up = "../" if pl else ""                # prefix to site root (assets + product pages)
    asset = up
    home = up
    self_url = SITE + ("pl/" if pl else "")
    en_url, pl_url = SITE, SITE + "pl/"
    lang_en_href = "../" if pl else "./"
    lang_pl_href = "./" if pl else "pl/"
    og_image = SITE + "assets/img/app-desktop.png"

    libs_html = "".join(lib_card(l, c, lang) for l in LIBS) + lib_cta(c)

    filters_html = "".join(
        f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">'
        f'{escape(v)}<span class="filter-count" data-count="{k}"></span></button>'
        for k, v in c["filters"]
    )

    stats_html = "".join(
        f'<li><strong>{escape(n)}</strong><span>{escape(t)}</span></li>' for n, t in c["stats"]
    )

    footer_products = "".join(
        f'<li><a href="{home}{a["page"]}">{escape(a["name"])}</a></li>' for a in APPS
    )

    nav = c["nav"]
    sa, sl, ss, sp = c["sec_apps"], c["sec_libs"], c["sec_stack"], c["sec_approach"]

    nav_links = f'''
          <a href="#apps">{escape(nav["apps"])}</a>
          <a href="#libraries">{escape(nav["libraries"])}</a>
          <a href="#stack">{escape(nav["stack"])}</a>
          <a href="#approach">{escape(nav["approach"])}</a>'''

    mobile_links = f'''
        <a href="#apps">{escape(nav["apps"])}</a>
        <a href="#libraries">{escape(nav["libraries"])}</a>
        <a href="#stack">{escape(nav["stack"])}</a>
        <a href="#approach">{escape(nav["approach"])}</a>
        <a href="{GH}" rel="noopener">{ico("github")}<span>GitHub</span>{ico("arrow-up-right", "ico-ext")}</a>'''

    return f'''<!doctype html>
<html lang="{c["lang"]}" data-theme="dark">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="{escape(c["desc"])}">
    <meta name="color-scheme" content="dark light">
    <link rel="canonical" href="{self_url}">
    <link rel="alternate" hreflang="en" href="{en_url}">
    <link rel="alternate" hreflang="pl" href="{pl_url}">
    <link rel="alternate" hreflang="x-default" href="{en_url}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="JustyBase">
    <meta property="og:locale" content="{"pl_PL" if pl else "en_US"}">
    <meta property="og:title" content="{escape(c["title"])}">
    <meta property="og:description" content="{escape(c["og_desc"])}">
    <meta property="og:url" content="{self_url}">
    <meta property="og:image" content="{og_image}">
    <meta property="og:image:width" content="3176">
    <meta property="og:image:height" content="1790">
    <meta property="og:image:alt" content="{escape(c["hero_alt"])}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{escape(c["title"])}">
    <meta name="twitter:description" content="{escape(c["og_desc"])}">
    <meta name="twitter:image" content="{og_image}">
    <title>{escape(c["title"])}</title>
    <link rel="icon" type="image/svg+xml" href="{asset}assets/img/favicon.svg">
    <link rel="preload" href="{asset}assets/fonts/instrument-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="{asset}assets/css/fonts.css">
    <link rel="stylesheet" href="{asset}assets/css/home.css">
    <script>
      (function () {{
        var d = document.documentElement;
        d.classList.add('js');
        try {{
          var t = localStorage.getItem('justybase-theme');
          d.dataset.theme = (t === 'light' || t === 'dark') ? t : 'dark';
        }} catch (e) {{ d.dataset.theme = 'dark'; }}
      }})();
    </script>
    <script src="{asset}assets/js/home.js" defer></script>
    <script type="application/ld+json">
      {{
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "JustyBase",
        "url": "{SITE}",
        "logo": "{SITE}assets/img/justybase-mark.svg",
        "sameAs": ["https://github.com/justybase"]
      }}
    </script>
  </head>
  <body id="top" data-lb-close="{escape(c["lb_close"])}" data-lb-label="{escape(c["lb_label"])}">
    <a class="skip-link" href="#main">{escape(c["skip"])}</a>

    <header class="site-header" data-header>
      <div class="container nav-wrap">
        <nav class="nav" aria-label="{escape(c["nav_aria"])}">
          <a class="brand" href="#top" aria-label="JustyBase">
            <img src="{asset}assets/img/justybase-mark.svg" alt="" width="28" height="28">
            <span>JustyBase</span>
          </a>
          <div class="nav-links">{nav_links}
          </div>
          <div class="nav-actions">
            <div class="lang-switch" role="group" aria-label="{escape(c["lang_aria"])}">
              <a href="{lang_pl_href}" lang="pl" hreflang="pl" aria-current="{"true" if pl else "false"}">PL</a>
              <span class="lang-slash" aria-hidden="true">/</span>
              <a href="{lang_en_href}" lang="en" hreflang="en" aria-current="{"false" if pl else "true"}">EN</a>
            </div>
            <button class="icon-btn theme-toggle" type="button" data-theme-toggle
                    data-label-light="{escape(c["theme_to_light"])}" data-label-dark="{escape(c["theme_to_dark"])}"
                    aria-label="{escape(c["theme_to_light"])}" title="{escape(c["theme_toggle"])}">
              {ico("sun", "ico-sun")}{ico("moon", "ico-moon")}
            </button>
            <a class="btn btn-sm btn-ghost nav-gh" href="{GH}" rel="noopener">{ico("github")}<span>GitHub</span></a>
            <button class="icon-btn menu-toggle" type="button" data-menu-toggle aria-expanded="false" aria-controls="mobile-menu"
                    aria-label="{escape(c["menu_open"])}" data-open-label="{escape(c["menu_open"])}" data-close-label="{escape(c["menu_close"])}">
              {ico("menu", "ico-menu")}{ico("close", "ico-x")}
            </button>
          </div>
        </nav>
        <div class="mobile-menu" id="mobile-menu" hidden>{mobile_links}
        </div>
      </div>
    </header>

    <main id="main">
      <section class="hero">
        <div class="hero-bg" aria-hidden="true"></div>
        <div class="container hero-inner">
          <h1>
            <span class="h1-line">{escape(c["h1a"])}</span>
            <span class="h1-line"><em>{escape(c["h1b"])}</em></span>
          </h1>
          <p class="hero-lead">{escape(c["lead"])}</p>
          <div class="hero-actions">
            <a class="btn btn-lg btn-solid" href="#apps">{escape(c["cta1"])}{ico("arrow-right", "ico-arr")}</a>
            <a class="btn btn-lg btn-ghost" href="{GH}" rel="noopener">{ico("github")}<span>{escape(c["cta2"])}</span></a>
          </div>
          <ul class="hero-stats">{stats_html}</ul>
        </div>

        <div class="container hero-stage-wrap">
          <div class="hero-stage">
            <figure class="stage-frame">
              <img src="{asset}assets/img/app-desktop.png" alt="{escape(c["hero_alt"])}" width="3176" height="1790"
                   data-zoom data-caption="{escape(c["hero_cap"])}" tabindex="0" role="button" aria-haspopup="dialog">
            </figure>
            <div class="stage-meta">
              <span class="stage-caption">{escape(c["hero_cap"])}</span>
              <span class="stage-specs">Avalonia <span aria-hidden="true">·</span> .NET 10 <span aria-hidden="true">·</span> Native AOT <span aria-hidden="true">·</span> Windows, Linux, macOS</span>
            </div>
          </div>
        </div>

        <div class="db-strip">
          <div class="container db-strip-inner">
            <span class="db-label">{escape(c["db_label"])}</span>
            <ul class="db-list">{db_items()}</ul>
          </div>
        </div>
      </section>

      <section class="section" id="apps">
        <div class="container">
          <header class="sec-head reveal">
            <div class="sec-head-main">
              {kicker(sa["num"], sa["label"])}
              <h2 class="sec-title">{escape(sa["h"])}</h2>
            </div>
            <p class="sec-lead">{escape(sa["lead"])}</p>
          </header>
          <div class="apps-grid reveal">{"".join(app_card(a, c, lang, home, asset, wide=(i == 2)) for i, a in enumerate(APPS))}
          </div>
        </div>
      </section>

      <section class="section" id="libraries">
        <div class="container">
          <header class="sec-head reveal">
            <div class="sec-head-main">
              {kicker(sl["num"], sl["label"])}
              <h2 class="sec-title">{escape(sl["h"])}</h2>
            </div>
            <p class="sec-lead">{escape(sl["lead"])}</p>
          </header>
          <div class="lib-toolbar reveal">
            <div class="segmented" role="group" aria-label="{escape(c["filter_aria"])}">{filters_html}</div>
            <a class="lib-toolbar-link" href="{GH}" rel="noopener"><span>github.com/justybase</span>{ico("arrow-up-right", "ico-ext")}</a>
          </div>
          <div class="lib-grid reveal">{libs_html}
          </div>
        </div>
      </section>

      <section class="section" id="stack">
        <div class="container">
          <header class="sec-head reveal">
            <div class="sec-head-main">
              {kicker(ss["num"], ss["label"])}
              <h2 class="sec-title">{escape(ss["h"])}</h2>
            </div>
            <p class="sec-lead">{escape(ss["lead"])}</p>
          </header>
          <ul class="stack-grid reveal">{stack_cells(lang)}
          </ul>
        </div>
      </section>

      <section class="section" id="approach">
        <div class="container">
          <div class="approach-band reveal">
            <div class="approach-top">
              <div>
                {kicker(sp["num"], sp["label"], light=True)}
                <h2 class="sec-title">{escape(sp["h"])}</h2>
              </div>
              <p class="approach-lead">{escape(sp["lead"])}</p>
            </div>
            <div class="principles">{principles(c)}
            </div>
          </div>
        </div>
      </section>

      <section class="section cta-section" id="contact">
        <div class="container">
          <div class="cta-inner reveal">
            {kicker("05", c["cta_kicker"], center=True)}
            <h2 class="cta-title">{escape(c["cta_h"])}</h2>
            <p class="cta-lead">{escape(c["cta_lead"])}</p>
            <div class="cta-actions">
              <a class="btn btn-lg btn-solid" href="{GH}" rel="noopener">{ico("github")}<span>{escape(c["cta_b1"])}</span>{ico("arrow-up-right", "ico-ext")}</a>
              <a class="btn btn-lg btn-ghost" href="#apps">{escape(c["cta_b2"])}</a>
            </div>
          </div>
        </div>
      </section>
    </main>

    <footer class="site-footer">
      <div class="container">
        <div class="footer-top">
          <div class="footer-brand">
            <a class="brand" href="#top" aria-label="JustyBase">
              <img src="{asset}assets/img/justybase-mark.svg" alt="" width="28" height="28">
              <span>JustyBase</span>
            </a>
            <p>{escape(c["foot_tagline"])}</p>
            <a class="footer-gh" href="{GH}" rel="noopener">{ico("github")}<span>github.com/justybase</span>{ico("arrow-up-right", "ico-ext")}</a>
          </div>
          <nav class="footer-col" aria-label="{escape(c["foot_products"])}">
            <h3>{escape(c["foot_products"])}</h3>
            <ul>{footer_products}</ul>
          </nav>
          <nav class="footer-col" aria-label="{escape(c["foot_sections"])}">
            <h3>{escape(c["foot_sections"])}</h3>
            <ul>
              <li><a href="#apps">{escape(nav["apps"])}</a></li>
              <li><a href="#libraries">{escape(nav["libraries"])}</a></li>
              <li><a href="#stack">{escape(nav["stack"])}</a></li>
              <li><a href="#approach">{escape(nav["approach"])}</a></li>
            </ul>
          </nav>
        </div>
        <div class="footer-bottom">
          <p>© 2026 JustyBase · Open source</p>
          <p class="footer-note">{escape(c["foot_note"])}</p>
          <a class="to-top" href="#top"><span>{escape(c["foot_top"])}</span>{ico("arrow-up")}</a>
        </div>
      </div>
      <div class="footer-wordmark" aria-hidden="true">JustyBase</div>
    </footer>
  </body>
</html>
'''


if __name__ == "__main__":
    (ROOT / "pl").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(render("en"), encoding="utf-8")
    (ROOT / "pl" / "index.html").write_text(render("pl"), encoding="utf-8")
    print("written index.html (EN), pl/index.html (PL)")
