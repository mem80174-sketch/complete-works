from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", F + "DejaVuSans-Bold.ttf"))

OUT = "/workspace/legal/09-new-ideas/catcher-v2-planetary-ppa-452/BLIND-NDA-TEASER-452.pdf"
W, H = letter
NAVY = HexColor("#0B2545"); BLUE = HexColor("#1F4E79"); GREY = HexColor("#4A4A4A")
LIGHT = HexColor("#EEF3F8"); LINE = HexColor("#C9D4E0"); GOLD = HexColor("#B8860B")

c = canvas.Canvas(OUT, pagesize=letter)
c.setTitle("Blind Executive Brief - U.S. Provisional Patent Application 64/227,522")
c.setAuthor("the project")
c.setSubject("Non-confidential overview for discussion under mutual NDA")
c.setCreator("the project")

# Header band
c.setFillColor(NAVY); c.rect(0, H - 92, W, 92, stroke=0, fill=1)
c.setFillColor(GOLD); c.rect(0, H - 96, W, 4, stroke=0, fill=1)
c.setFillColor(HexColor("#FFFFFF"))
c.setFont("DVB", 9.5); c.drawString(48, H - 30, "BLIND EXECUTIVE BRIEF  |  NON-CONFIDENTIAL OVERVIEW")
c.setFont("DVB", 17.5); c.drawString(48, H - 55, "Moon and Mars Heavy-Lander Landing and")
c.drawString(48, H - 76, "Surface-Operations Infrastructure")

y = H - 124
c.setFillColor(NAVY); c.setFont("DVB", 10.5)
c.drawString(48, y, "U.S. Provisional Patent Application No. 64/227,522")
c.setFont("DV", 10.5); c.setFillColor(GREY)
c.drawString(372, y, "|   Filed December 22, 2026")
y -= 15
c.setFillColor(GREY); c.setFont("DV", 10)
c.drawString(48, y, "lifornia")

body = ParagraphStyle("b", fontName="DV", fontSize=10.2, leading=14.2, textColor=HexColor("#1A1A1A"))
bul = ParagraphStyle("l", parent=body, leftIndent=14, bulletIndent=2, spaceAfter=5)
hdr = ParagraphStyle("h", fontName="DVB", fontSize=11.5, leading=14, textColor=BLUE, spaceBefore=4, spaceAfter=5)

story = []
def H_(t): story.append(Paragraph(t, hdr))
def P(t): story.append(Paragraph(t, body))
def B(t): story.append(Paragraph(t, bul, bulletText="\u2022"))

story.append(Paragraph("", ParagraphStyle("sp", fontSize=1, leading=12)))
H_("Overview")
P("An independent inventor's patent-pending infrastructure for landing heavy landers, including Starship, on the Moon and Mars and supporting surface operations there. It is offered for technical review and licensing discussion strictly under a mutual nondisclosure agreement.")
story.append(Paragraph("", ParagraphStyle("sp", fontSize=1, leading=8)))
H_("Key outcomes")
B("<b>Zero hull modifications</b> to stock Starship. No changes to the vehicle are required.")
B("<b>Single-launch deployment.</b> The infrastructure is delivered in one Cargo Starship launch.")
B("<b>Higher payload and lower recurring cost.</b> It removes the recurring per-flight payload penalty of landing hardware carried on every flight, supporting higher delivered payload and lower recurring cost per flight across multi-flight Moon and Mars campaigns.")
B("<b>Analyzed for both destinations.</b> Physics-modeled and simulation-tested across lunar and Martian gravity.")
B("<b>Civilian and commercial use.</b> Intended for civil space agencies and commercial lunar and Mars operators.")
story.append(Paragraph("", ParagraphStyle("sp", fontSize=1, leading=4)))
H_("Licensing")
P("Flexible, non-exclusive licensing is available, either as an individual license or as part of a bundle. Terms are open for discussion under mutual NDA.")
story.append(Paragraph("", ParagraphStyle("sp", fontSize=1, leading=8)))
H_("Disclosure")
P("This brief describes outcomes only. Technical details, design information, and supporting analysis are shared only after a mutual NDA is in place. No technical material is attached.")

frame = Frame(48, 150, W - 96, y - 14 - 150, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, showBoundary=0)
frame.addFromList(story, c)
print("remaining story items:", len(story))

# Contact box
bx, by, bw, bh = 48, 62, W - 96, 78
c.setFillColor(LIGHT); c.setStrokeColor(LINE); c.roundRect(bx, by, bw, bh, 6, stroke=1, fill=1)
c.setFillColor(NAVY); c.setFont("DVB", 10.5); c.drawString(bx + 14, by + bh - 19, "Contact")
c.setFillColor(HexColor("#1A1A1A")); c.setFont("DV", 10)
c.drawString(bx + 14, by + bh - 36, "the project   |   California")
c.drawString(bx + 14, by + bh - 51, "Email: [email-redacted]   |   Web: [site-redacted]")
c.drawString(bx + 14, by + bh - 66, "ORCID: [REDACTED]")

c.setFillColor(GREY); c.setFont("DV", 7.8)
c.drawString(48, 40, "Outcomes only. Technical disclosure strictly under mutual NDA.")
c.drawRightString(W - 48, 40, "U.S. Provisional Patent Application 64/227,522")
c.showPage(); c.save()
