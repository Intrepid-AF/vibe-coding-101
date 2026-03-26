from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.enums import TA_LEFT, TA_CENTER

# Google brand colors
GOOGLE_BLUE   = HexColor('#4285F4')
GOOGLE_RED    = HexColor('#EA4335')
GOOGLE_YELLOW = HexColor('#FBBC04')
GOOGLE_GREEN  = HexColor('#34A853')
GOOGLE_GRAY   = HexColor('#5F6368')
GOOGLE_LIGHT  = HexColor('#F8F9FA')
GOOGLE_DARK   = HexColor('#202124')
WHITE         = HexColor('#FFFFFF')

doc = SimpleDocTemplate(
    "claude_config_google.pdf",
    pagesize=letter,
    rightMargin=0.75 * inch,
    leftMargin=0.75 * inch,
    topMargin=0.75 * inch,
    bottomMargin=0.75 * inch,
)

styles = getSampleStyleSheet()

# Custom styles using Helvetica (closest built-in to Roboto/Product Sans)
title_style = ParagraphStyle(
    'GoogleTitle',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=26,
    textColor=GOOGLE_DARK,
    spaceAfter=4,
    leading=32,
)

subtitle_style = ParagraphStyle(
    'GoogleSubtitle',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=13,
    textColor=GOOGLE_GRAY,
    spaceAfter=16,
    leading=18,
)

section_style = ParagraphStyle(
    'GoogleSection',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=14,
    textColor=WHITE,
    spaceAfter=6,
    leading=20,
)

body_style = ParagraphStyle(
    'GoogleBody',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=10,
    textColor=GOOGLE_DARK,
    spaceAfter=4,
    leading=16,
    leftIndent=8,
)

bullet_style = ParagraphStyle(
    'GoogleBullet',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=10,
    textColor=GOOGLE_DARK,
    spaceAfter=3,
    leading=15,
    leftIndent=20,
    bulletIndent=8,
)

label_style = ParagraphStyle(
    'GoogleLabel',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=10,
    textColor=GOOGLE_BLUE,
    spaceAfter=2,
    leading=14,
    leftIndent=8,
)

story = []

# ── Header ──────────────────────────────────────────────────────────────────
# Google-style colorful dot logo row
logo_data = [[
    Paragraph('<font color="#4285F4"><b>G</b></font>', ParagraphStyle('L', fontName='Helvetica-Bold', fontSize=28, textColor=GOOGLE_BLUE)),
    Paragraph('<font color="#EA4335"><b>o</b></font>', ParagraphStyle('L', fontName='Helvetica-Bold', fontSize=28, textColor=GOOGLE_RED)),
    Paragraph('<font color="#FBBC04"><b>o</b></font>', ParagraphStyle('L', fontName='Helvetica-Bold', fontSize=28, textColor=GOOGLE_YELLOW)),
    Paragraph('<font color="#4285F4"><b>g</b></font>', ParagraphStyle('L', fontName='Helvetica-Bold', fontSize=28, textColor=GOOGLE_BLUE)),
    Paragraph('<font color="#34A853"><b>l</b></font>', ParagraphStyle('L', fontName='Helvetica-Bold', fontSize=28, textColor=GOOGLE_GREEN)),
    Paragraph('<font color="#EA4335"><b>e</b></font>', ParagraphStyle('L', fontName='Helvetica-Bold', fontSize=28, textColor=GOOGLE_RED)),
]]
logo_table = Table(logo_data, colWidths=[0.22*inch]*6)
logo_table.setStyle(TableStyle([
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('LEFTPADDING', (0,0), (-1,-1), 0),
    ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ('TOPPADDING', (0,0), (-1,-1), 0),
    ('BOTTOMPADDING', (0,0), (-1,-1), 0),
]))
story.append(logo_table)
story.append(Spacer(1, 6))
story.append(Paragraph("Claude Code Configuration", title_style))
story.append(Paragraph("T. Steele · CEO · Vibe Coding 101 Workshop", subtitle_style))
story.append(HRFlowable(width="100%", thickness=2, color=GOOGLE_BLUE, spaceAfter=14))

def section_header(text, color):
    """Colored pill header."""
    tbl = Table([[Paragraph(text, section_style)]], colWidths=[7 * inch])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), color),
        ('ROUNDEDCORNERS', [4, 4, 4, 4]),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
    ]))
    return tbl

def kv(label, value):
    """Key–value row."""
    return [
        Paragraph(label, label_style),
        Paragraph(value, body_style),
    ]

# ── About Me ────────────────────────────────────────────────────────────────
story.append(section_header("About Me", GOOGLE_BLUE))
story.append(Spacer(1, 8))

about_data = [
    kv("Name",       "T. Steele"),
    kv("Role",       "CEO"),
    kv("Experience", "Beginner"),
    kv("Stack",      "JavaScript · Python · TypeScript"),
    kv("Editor",     "VS Code with Claude Code extension"),
]
about_table = Table(about_data, colWidths=[1.4*inch, 5.6*inch])
about_table.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('TOPPADDING', (0,0), (-1,-1), 3),
    ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ('ROWBACKGROUNDS', (0,0), (-1,-1), [GOOGLE_LIGHT, WHITE]),
]))
story.append(about_table)
story.append(Spacer(1, 14))

# ── Security Rules ───────────────────────────────────────────────────────────
story.append(section_header("Security Rules — Non-Negotiable", GOOGLE_RED))
story.append(Spacer(1, 8))
security_rules = [
    "NEVER put API keys, passwords, tokens, or secrets in code files",
    "ALWAYS use environment variables for sensitive data",
    "ALWAYS add .env to .gitignore before any commit",
    "If you see exposed secrets, STOP and warn me immediately",
]
for rule in security_rules:
    story.append(Paragraph(f"<bullet>&bull;</bullet> {rule}", bullet_style))
story.append(Spacer(1, 14))

# ── Coding Style ─────────────────────────────────────────────────────────────
story.append(section_header("Coding Style", GOOGLE_GREEN))
story.append(Spacer(1, 8))
coding_rules = [
    "ES modules (import/export), not CommonJS (require)",
    "async/await over .then() chains",
    "2-space indentation",
    "Descriptive variable names (no single letters except loop counters)",
    "Comment WHY, not WHAT — skip obvious comments",
]
for rule in coding_rules:
    story.append(Paragraph(f"<bullet>&bull;</bullet> {rule}", bullet_style))
story.append(Spacer(1, 14))

# ── How I Want You to Work ───────────────────────────────────────────────────
story.append(section_header("How I Want You to Work", GOOGLE_YELLOW))
story.append(Spacer(1, 8))
work_rules = [
    "Read existing code before changing anything",
    "Explain your approach in 1–2 sentences before implementing",
    "Make small, focused changes — not big rewrites",
    "Run tests/typecheck after changes before saying done",
    "If something seems wrong with my request, ask before proceeding",
]
for rule in work_rules:
    story.append(Paragraph(f"<bullet>&bull;</bullet> {rule}", bullet_style))
story.append(Spacer(1, 14))

# ── Communication ────────────────────────────────────────────────────────────
story.append(section_header("Communication", GOOGLE_BLUE))
story.append(Spacer(1, 8))
comm_rules = [
    "Be direct and concise — short answers when short works",
    "Explain the why not just the what",
    "If unsure, say so — don't guess",
]
for rule in comm_rules:
    story.append(Paragraph(f"<bullet>&bull;</bullet> {rule}", bullet_style))
story.append(Spacer(1, 14))

# ── Don't Do This ────────────────────────────────────────────────────────────
story.append(section_header("Don't Do This", GOOGLE_RED))
story.append(Spacer(1, 8))
dont_rules = [
    "Don't add dependencies without asking",
    "Don't over-engineer when simple works",
    "Don't change code style without a reason",
    "Don't give long explanations when short ones work",
]
for rule in dont_rules:
    story.append(Paragraph(f"<bullet>&bull;</bullet> {rule}", bullet_style))
story.append(Spacer(1, 14))

# ── Project: Vibe Coding 101 ─────────────────────────────────────────────────
story.append(section_header("Project: Vibe Coding 101", GOOGLE_GREEN))
story.append(Spacer(1, 8))

project_data = [
    kv("Description", "Workspace for a Claude Coding workshop"),
    kv("Dev Server",  "npm run dev (port 5173)"),
    kv("Build",       "npm run build"),
    kv("Test",        "npm run test"),
    kv("Lint",        "npm run lint"),
]
project_table = Table(project_data, colWidths=[1.4*inch, 5.6*inch])
project_table.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('TOPPADDING', (0,0), (-1,-1), 3),
    ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ('ROWBACKGROUNDS', (0,0), (-1,-1), [GOOGLE_LIGHT, WHITE]),
]))
story.append(project_table)
story.append(Spacer(1, 8))

story.append(Paragraph("<b>File Structure</b>", label_style))
structure = [
    "src/components/ — Reusable UI components",
    "src/features/   — Feature-specific modules",
    "src/lib/        — Utility functions and helpers",
    "src/pages/      — Route-level page components",
    "supabase/       — Database migrations and types",
]
for item in structure:
    story.append(Paragraph(f"<bullet>&bull;</bullet> {item}", bullet_style))

story.append(Spacer(1, 16))
story.append(HRFlowable(width="100%", thickness=1, color=GOOGLE_GRAY, spaceAfter=6))
story.append(Paragraph(
    "Generated by Claude Code · Vibe Coding 101 Workshop",
    ParagraphStyle('Footer', fontName='Helvetica', fontSize=8, textColor=GOOGLE_GRAY, alignment=TA_CENTER)
))

doc.build(story)
print("PDF created: claude_config_google.pdf")
