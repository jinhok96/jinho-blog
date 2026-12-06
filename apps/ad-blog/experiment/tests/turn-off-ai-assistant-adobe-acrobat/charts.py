"""turn-off-ai-assistant-adobe-acrobat 본문 그래픽 4장

실행: python3 -I charts.py <출력 폴더>
- acrobat-ai-switch-by-app.webp: Acrobat 앱마다 따로 있는 AI 스위치 위치
- generative-ai-preferences-options.webp: 데스크톱 Preferences > Generative AI 체크박스별 효과
- where-your-pdf-goes.webp: AI Assistant를 쓸 때 문서가 가는 곳과 남는 시간
- acrobat-extension-ai-settings.webp: Chrome·Edge용 Acrobat 확장의 Generative AI 탭 (패키지 26.11.2.0)
근거는 factcheck.md 표 (Adobe 도움말 'Turn off generative AI features'·모바일판·'AI Assistant chat history',
Acrobat Studio for Enterprise 보안 개요 2026-08, 확장 패키지 dist/preferences-config.json·_locales/en/messages.json)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def box(ax, x, y, w, h, face, edge=None, lw=1.5, r=0.012):
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f'round,pad=0,rounding_size={r}',
            facecolor=face, edgecolor=edge or face, lw=lw, transform=ax.transAxes,
        )
    )


def arrow(ax, x1, y1, x2, y2, color):
    ax.add_patch(
        FancyArrowPatch(
            (x1, y1), (x2, y2), transform=ax.transAxes,
            arrowstyle='-|>', mutation_scale=16, color=color, lw=1.8,
        )
    )


def canvas():
    fig = plt.figure(figsize=cs.FIGSIZE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    return fig, ax


def checkbox(ax, x, y, on, size=0.022):
    """체크 상자: 켜짐 = accent 채움 + 흰 체크, 꺼짐 = 빈 상자"""
    h = size * 1200 / 675
    box(ax, x, y - h / 2, size, h, cs.ACCENT if on else cs.BACKGROUND, cs.ACCENT if on else cs.MUTED, lw=1.8, r=0.004)
    if on:
        ax.plot([x + size * 0.22, x + size * 0.45, x + size * 0.80], [y, y - h * 0.22, y + h * 0.25],
                transform=ax.transAxes, color=cs.BACKGROUND, lw=2.4, solid_capstyle='round')


# 1) 앱마다 따로 있는 스위치
fig, ax = canvas()
cs.header(fig, 'Each Acrobat app has its own AI switch', 'Turning off generative AI in one place leaves the others as they were')
rows = [
    ('Acrobat or Reader, Windows', 'Menu > Preferences > Generative AI', 'Clear the checkbox', True),
    ('Acrobat or Reader, Mac', 'Acrobat or View menu > Preferences >\nGenerative AI', 'Same checkbox', True),
    ('Acrobat app, iPhone or Android', 'Profile icon > Preferences', 'Turn off the toggle', True),
    ('Acrobat extension, Chrome or Edge', 'Extension options > Generative AI', 'Two switches', True),
    ('Acrobat on the web', 'No switch in Adobe\'s current help pages', 'Clear chat per file', False),
    ('Work or school account', 'Adobe Admin Console', 'Your IT admin decides', False),
]
top = 0.735
for i, (app, where, what, hi) in enumerate(rows):
    y = top - i * 0.105
    box(ax, 0.03, y - 0.04, 0.32, 0.08, cs.SURFACE, cs.ACCENT if hi else cs.BORDER, lw=2 if hi else 1.5)
    ax.text(0.045, y, app, transform=ax.transAxes, fontsize=13.5, fontweight='semibold', color=cs.FOREGROUND, va='center')
    arrow(ax, 0.355, y, 0.39, y, cs.ACCENT if hi else cs.MUTED)
    ax.text(0.40, y, where, transform=ax.transAxes, fontsize=13.5, color=cs.FOREGROUND, va='center', fontweight='bold' if hi else 'normal', linespacing=1.25)
    ax.text(0.79, y, what, transform=ax.transAxes, fontsize=13, color=cs.MUTED, va='center')
cs.footer(
    fig,
    'Sources: Adobe Help Center "Turn off generative AI features" (desktop, updated Apr 28, 2026; mobile, May 12, 2026), "Keyboard shortcuts",',
    '"Administer Acrobat Studio for enterprise"; Acrobat extension 26.11.2.0 settings file. Read December 6, 2026. We did not run Acrobat itself.',
)
cs.save(fig, OUT / 'acrobat-ai-switch-by-app.webp')


# 2) Preferences > Generative AI 체크박스별 효과
fig, ax = canvas()
cs.header(fig, 'What each checkbox under Generative AI does', 'Acrobat on Windows and Mac, Menu > Preferences > Generative AI, as shown in Adobe\'s own help image')
box(ax, 0.03, 0.655, 0.94, 0.13, cs.SURFACE, cs.ACCENT, lw=2)
checkbox(ax, 0.05, 0.72, False)
ax.text(0.085, 0.738, 'Enable generative AI features in Acrobat', transform=ax.transAxes, fontsize=15, fontweight='bold', color=cs.FOREGROUND, va='center')
ax.text(0.085, 0.69, 'Clear it to stop files from going to Adobe\'s cloud AI service. Turns off AI Assistant and generative summary', transform=ax.transAxes,
        fontsize=12.5, color=cs.FOREGROUND, va='center')
sub = [
    ('Show AI query bar on document', 'The "ask a question" bar on an open PDF'),
    ('Show AI video cards', 'AI previews that replace starred documents (restart)'),
    ('Enable document editing using AI Assistant', 'Editing a PDF by chatting (restart)'),
    ('Show AI highlights on Quick Tools', 'AI items in the quick tools bar'),
    ('Show suggested prompts from AI Assistant', 'Ready-made questions AI Assistant offers'),
]
ax.text(0.05, 0.6, 'Or keep AI on and hide parts of it:', transform=ax.transAxes, fontsize=13, color=cs.MUTED, va='center', fontweight='semibold')
for i, (name, eff) in enumerate(sub):
    y = 0.535 - i * 0.075
    checkbox(ax, 0.07, y, True, size=0.019)
    ax.text(0.1, y, name, transform=ax.transAxes, fontsize=13.5, color=cs.FOREGROUND, va='center', fontweight='semibold')
    ax.text(0.53, y, eff, transform=ax.transAxes, fontsize=12.5, color=cs.MUTED, va='center')
box(ax, 0.07, 0.115, 0.25, 0.06, cs.BACKGROUND, cs.FOREGROUND, lw=1.5)
ax.text(0.195, 0.145, 'Clear AI Assistant chat history', transform=ax.transAxes, fontsize=13, color=cs.FOREGROUND, va='center', ha='center', fontweight='semibold')
ax.text(0.34, 0.145, 'Deletes past chats. Adobe doesn\'t say the checkbox above does that', transform=ax.transAxes, fontsize=12.5, color=cs.MUTED, va='center')
cs.footer(
    fig,
    'Source: checkbox names read from the Preferences image on Adobe\'s "Turn off generative AI features" help page (updated Apr 28, 2026), December 6, 2026.',
    'Options can differ by Acrobat version (Adobe Community post on these settings, Nov 2025). Short descriptions are ours, from each label.',
)
cs.save(fig, OUT / 'generative-ai-preferences-options.webp')


# 3) 문서가 가는 곳과 남는 시간
fig, ax = canvas()
cs.header(fig, 'Where your PDF goes when you use AI Assistant', 'Adobe\'s description of AI Assistant and generative summary, and how long each copy stays')
nodes = [
    (0.03, 'Your PDF', 'Sent from Acrobat when\nyou open AI Assistant\nor a summary'),
    (0.275, 'Acrobat Generative\nAI Service', 'Adobe servers on AWS.\nExtracted text, questions\nand answers cached\nfor 12 hours'),
    (0.52, 'Azure OpenAI', 'Writes the answer.\nAdobe turned off\nMicrosoft\'s logging and\nabuse monitoring'),
    (0.765, 'Answer back\nto you', 'With links to the\nsentences it used'),
]
for x, title, body in nodes:
    box(ax, x, 0.43, 0.205, 0.34, cs.SURFACE, cs.BORDER)
    ax.text(x + 0.014, 0.745, title, transform=ax.transAxes, fontsize=13.5, fontweight='bold', color=cs.FOREGROUND, va='top', linespacing=1.2)
    ax.text(x + 0.014, 0.635, body, transform=ax.transAxes, fontsize=12, color=cs.FOREGROUND, va='top', linespacing=1.35)
for x in (0.238, 0.483, 0.728):
    arrow(ax, x, 0.6, x + 0.034, 0.6, cs.ACCENT)
facts = [
    ('Chat history', 'Kept on your device in the desktop and mobile apps, or in Adobe cloud storage on the web, until you clear it'),
    ('Training', 'Adobe says it doesn\'t use customer data to train outside AI models, and Azure OpenAI stores none of it'),
    ('Flagged answers', 'If you report an answer as harmful, Adobe keeps that content for 30 days'),
]
for i, (k, v) in enumerate(facts):
    y = 0.335 - i * 0.075
    box(ax, 0.03, y - 0.027, 0.17, 0.054, cs.ACCENT)
    ax.text(0.115, y, k, transform=ax.transAxes, fontsize=12.5, fontweight='bold', color=cs.BACKGROUND, va='center', ha='center')
    ax.text(0.215, y, v, transform=ax.transAxes, fontsize=12.3, color=cs.FOREGROUND, va='center')
cs.footer(
    fig,
    'Sources: Adobe, "Adobe Acrobat Studio for Enterprise" security overview (August 2026); Adobe Help Center "AI Assistant chat history"',
    '(updated Oct 22, 2026) and "Content Analysis FAQ" (updated Jun 4, 2026). Read December 6, 2026.',
)
cs.save(fig, OUT / 'where-your-pdf-goes.webp')


# 4) Chrome·Edge 확장의 Generative AI 탭
fig, ax = canvas()
cs.header(fig, 'The Acrobat extension\'s Generative AI settings', 'Chrome and Edge extension version 26.11.2.0, read from the extension\'s own settings file')
items = [
    (0, True, 'Turn on generative AI features in Acrobat', 'AI on PDFs opened in the extension. On by default'),
    (0, True, 'Turn on generative AI in your browser', 'AI Assistant on any webpage. On by default'),
    (1, True, 'Show AI options in the AI Assistant panel', 'On by default'),
    (1, True, 'Always display suggested prompts while browsing webpages', 'On by default'),
    (0, False, 'Show AI Assistant button', 'Button at the edge of the window. Off by default'),
    (0, None, 'Websites where AI Assistant is disabled', 'List filled by "Disable for this site"'),
]
for i, (indent, on, name, note) in enumerate(items):
    y = 0.735 - i * 0.1
    x = 0.05 + indent * 0.04
    if on is None:
        box(ax, x, y - 0.018, 0.022, 0.036, cs.BACKGROUND, cs.MUTED)
        ax.text(x + 0.011, y, '+', transform=ax.transAxes, fontsize=12, color=cs.MUTED, ha='center', va='center', fontweight='bold')
    else:
        checkbox(ax, x, y, on)
    ax.text(x + 0.035, y, name, transform=ax.transAxes, fontsize=14 if indent == 0 else 13, color=cs.FOREGROUND, va='center',
            fontweight='bold' if indent == 0 else 'semibold')
    ax.text(0.62, y, note, transform=ax.transAxes, fontsize=12.5, color=cs.MUTED, va='center')
ax.text(0.05, 0.135, 'To turn off all AI in the extension, clear the first two. Work and school IT admins can switch it off for everyone with a policy.',
        transform=ax.transAxes, fontsize=12.8, color=cs.FOREGROUND, va='center', fontweight='semibold')
cs.footer(
    fig,
    'Source: Adobe Acrobat extension 26.11.2.0 from the Chrome Web Store, settings file dist/preferences-config.json and English labels, read December 6, 2026.',
    'We read the files; we did not run the extension. Some items appear only for some accounts or regions. Default = before you change anything.',
)
cs.save(fig, OUT / 'acrobat-extension-ai-settings.webp')
