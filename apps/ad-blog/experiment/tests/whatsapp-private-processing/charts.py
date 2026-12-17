"""whatsapp-private-processing 본문 그래픽 3장 + 캡처 2장 변환

실행: python3 -I charts.py <출력 폴더>
- private-processing-request-path.webp: 요청이 가는 길과 단계마다 볼 수 있는 것 (백서 V4 4~5쪽)
- private-processing-what-leaves.webp: 봉인된 서버 안에 남는 것과 밖으로 나가는 것 (Help Center + 백서 38쪽)
- private-processing-audit-findings.webp: Trail of Bits 감사 28건 심각도·상태 (count_findings.py와 같은 표)
- help-how-it-works.webp / whitepaper-report-fields.webp: screens/*.png를 잘라 WebP로
근거는 factcheck.md 표 (2026-12-17 UTC 사본)
"""

import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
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


def canvas():
    fig = plt.figure(figsize=cs.FIGSIZE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    return fig, ax


def t(ax, x, y, s, **kw):
    kw.setdefault('fontsize', 12.5)
    kw.setdefault('va', 'center')
    ax.text(x, y, s, transform=ax.transAxes, **kw)


def arrow(ax, x0, x1, y, color):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), transform=ax.transAxes, arrowstyle='-|>',
                                 mutation_scale=16, color=color, lw=1.8))


# 1) 요청이 가는 길과 단계마다 볼 수 있는 것
fig, ax = canvas()
cs.header(fig, 'How a Private Processing request travels, and who can see what',
          'Your phone checks the sealed server against a public log before it sends anything')
steps = [
    ('Your phone', ['Gets an anonymous', 'pass that proves it is', 'a real WhatsApp app'],
     'Sees: everything', False),
    ('Third-party relay', ['Passes the request', 'on without being', 'able to open it'],
     'Sees: your IP address,\nnot the message', False),
    ('Meta gateway', ['Routes it to a sealed', 'server without', 'knowing who you are'],
     'Sees: an encrypted request,\nnot your IP or message', False),
    ('Sealed server (TEE)', ['AMD and NVIDIA chips', 'keep the memory', 'encrypted and locked'],
     'Sees: the message, only\nduring the session', True),
]
xs = [0.03, 0.275, 0.52, 0.765]
w = 0.205
for (name, lines, sees, accent), x in zip(steps, xs):
    box(ax, x, 0.36, w, 0.42, cs.SURFACE, edge=cs.ACCENT if accent else None, lw=2.2 if accent else 1.5)
    t(ax, x + 0.016, 0.725, name, fontsize=14, fontweight='bold', color=cs.ACCENT if accent else cs.FOREGROUND)
    for i, ln in enumerate(lines):
        t(ax, x + 0.016, 0.645 - i * 0.055, ln, fontsize=12, color=cs.FOREGROUND)
    t(ax, x + 0.016, 0.43, sees, fontsize=11.4, color=cs.MUTED, fontweight='semibold', linespacing=1.35)
for x0 in xs[:-1]:
    arrow(ax, x0 + w + 0.004, x0 + w + 0.036, 0.57, cs.FOREGROUND)
box(ax, 0.03, 0.185, 0.94, 0.12, cs.SURFACE)
t(ax, 0.046, 0.262, 'Before sending:', fontsize=12.2, fontweight='bold', color=cs.ACCENT)
t(ax, 0.17, 0.262, "the phone compares the server's code fingerprint with a public log run by a third party (currently Cloudflare)",
  fontsize=11.6, color=cs.FOREGROUND)
t(ax, 0.046, 0.218, 'After the reply:', fontsize=12.2, fontweight='bold', color=cs.ACCENT)
t(ax, 0.17, 0.218, 'the answer comes back encrypted for your phone only, and the server keeps no copy of the messages',
  fontsize=11.6, color=cs.FOREGROUND)
cs.footer(fig, "Source: Meta, 'Private Processing for WhatsApp Overview' technical white paper V4 (December 9, 2026), pages 4-6",
          'Simplified. Encryption keys for the relay come from a third-party CDN (currently Fastly)')
cs.save(fig, OUT / 'private-processing-request-path.webp')

# 2) 봉인된 서버 안에 남는 것과 밖으로 나가는 것
fig, ax = canvas()
cs.header(fig, 'What stays sealed and what leaves when Meta AI uses Private Processing',
          'Highlighted rows leave the sealed server or reach Meta in a form Meta can read')
cols = [(0.045, 'What you do'), (0.355, 'Where it goes'), (0.69, 'What Meta says happens')]
for x, name in cols:
    t(ax, x, 0.80, name, fontsize=12.3, color=cs.MUTED, fontweight='semibold')
rows = [
    ('Summarize unread messages', 'or ask for writing help', 'Sealed server (TEE)', 'encrypted end to end',
     'Meta and WhatsApp can\'t read it;', 'not stored after the session', False),
    ('Incognito chat or side chat', 'with Meta AI', 'Sealed server (TEE)', 'encrypted end to end',
     'Not stored after the session; Incognito', 'chats disappear when you exit', False),
    ('A question that needs', 'fresh facts from the web', 'A search query leaves the', 'TEE in plaintext to Meta',
     'Up to 5 queries of 100 characters,', 'not linked to your account', True),
    ('Download a Private', 'Processing report', 'Made on your phone', 'as a ZIP file',
     'Only you can open it;', 'turning reports off deletes it', False),
    ('Regular Meta AI chat', 'or an @Meta AI mention', 'Meta AI, not Private', 'Processing',
     'Meta receives prompts and may', 'use them to improve its AI', True),
]
y = 0.715
for n1, n2, a1, a2, b1, b2, accent in rows:
    box(ax, 0.03, y - 0.052, 0.94, 0.104, cs.SURFACE)
    color = cs.ACCENT if accent else cs.FOREGROUND
    t(ax, 0.045, y + 0.019, n1, fontsize=12.4, fontweight='bold', color=color)
    t(ax, 0.045, y - 0.021, n2, fontsize=11.6, color=cs.MUTED)
    for x, a, b in [(0.355, a1, a2), (0.69, b1, b2)]:
        t(ax, x, y + 0.019, a, fontsize=12.0, color=cs.FOREGROUND)
        t(ax, x, y - 0.021, b, fontsize=12.0, color=cs.FOREGROUND)
    y -= 0.12
cs.footer(fig, "Sources: WhatsApp Help Center 'About Private Processing', 'How to download your Private Processing report',",
          "'About AI experiences available through WhatsApp'; Meta Private Processing white paper V4, page 38 (as of December 2026)")
cs.save(fig, OUT / 'private-processing-what-leaves.webp')

# 3) Trail of Bits 감사 28건 심각도·상태 (감사 보고서 Summary of Findings 표)
text = (HERE / 'source-tob-audit.txt').read_text(encoding='utf-8')
start = text.index('The table below summarizes the findings')
end = text.index('Detailed Findings', start)
rows = []
for line in text[start:end].splitlines():
    m = re.match(r'\s+(\d{1,2})\s{2,}(.+?)\s{2,}(High|Medium|Low|Informational)\s+(High|Medium|Low|N/A)\s+'
                 r'(Resolved|Unresolved|Partially)', line)
    if m:
        rows.append((int(m.group(1)), m.group(3), m.group(5)))
assert len(rows) == 28, len(rows)
cnt = Counter((sev, st) for _, sev, st in rows)
fig, ax = cs.figure()
fig.subplots_adjust(left=0.2, right=0.94, bottom=0.2, top=0.76)
ax.set_xlim(0, 14)
ax.set_ylim(-0.6, 3.6)
sevs = ['High', 'Medium', 'Low', 'Informational']
labels = {'High': 'High severity', 'Medium': 'Medium', 'Low': 'Low', 'Informational': 'Informational'}
statuses = [('Resolved', cs.ACCENT, 'Fixed'), ('Partially', cs.FOREGROUND, 'Partly fixed'),
            ('Unresolved', cs.MUTED, 'Not fixed')]
for i, sev in enumerate(sevs):
    yy = len(sevs) - 1 - i
    left = 0
    for st, color, name in statuses:
        n = cnt.get((sev, st), 0)
        if n:
            cs.rounded_barh(ax, yy, left, n - 0.08, 0.56, color)
            ax.text(left + (n - 0.08) / 2, yy, str(n), ha='center', va='center', fontsize=12.5,
                    fontweight='bold', color=cs.BACKGROUND)
            left += n
    ax.text(left + 0.25, yy, f'{left} total', va='center', fontsize=12, color=cs.MUTED)
ax.set_yticks(range(len(sevs)))
ax.set_yticklabels([labels[s] for s in reversed(sevs)], fontsize=13)
ax.set_xlabel('Number of findings', fontsize=12, color=cs.MUTED)
for (st, color, name), x in zip(statuses, [0.2, 0.3, 0.44]):
    fig.text(x, 0.815, '\u25A0', color=color, fontsize=15, va='center')
    fig.text(x + 0.022, 0.815, name, color=cs.FOREGROUND, fontsize=12.5, va='center', fontweight='semibold')
cs.header(fig, "Trail of Bits found 28 issues in WhatsApp Private Processing before launch",
          'Status after Meta\u2019s fixes, counted from the audit report\u2019s own summary table')
cs.footer(fig, "Source: Trail of Bits, 'Meta WhatsApp Private Processing Security Assessment' (final report August 26, 2025,",
          'published April 7, 2026), Summary of Findings table, counted by our script')
cs.save(fig, OUT / 'private-processing-audit-findings.webp')

# 4) 캡처 → WebP
im = Image.open(HERE / 'screens/help-how-it-works.png').convert('RGB')
im.save(OUT / 'help-how-it-works.webp', 'WEBP', quality=88)
im = Image.open(HERE / 'screens/wp-p40-40.png').convert('RGB')
# 37쪽(PDF 40쪽) 150 dpi: 제목~표 끝만, 아래 Meta 로고·쪽 번호는 잘라 냄
im.crop((60, 90, 1215, 1410)).save(OUT / 'whitepaper-report-fields.webp', 'WEBP', quality=88)
print('done', sorted(p.name for p in OUT.iterdir()))
