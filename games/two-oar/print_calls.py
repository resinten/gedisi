from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

c = Canvas("Two-Oar-Thief-Calls.pdf", pagesize=(612,792))
c.setTitle("Kir Peyam Xepala | Six table cards")
def text(x,y,label,size=10,bold=False,color="#162F40"):
    font = "Helvetica-Bold" if bold else "Helvetica"
    assert x+c.stringWidth(label,font,size)<262,label
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    c.drawString(x,y,label)

for i in range(6):
    c.saveState()
    c.translate(36+270*(i%2),36+240*(i//2))
    c.setStrokeColor(HexColor("#A2B1B1"))
    c.rect(0,0,270,240)
    text(12,216,"Kir Peyam Xepala",16,True)
    text(12,201,"TWO OAR THIEF    /    GEDISI    /    TRIAL 02",8,True,"#146C64")
    for j,(name,sound,gloss) in enumerate([
        ("Ha velen?", "hah VEH-len", "Ready?"),
        ("Ia. / Ke.", "EYE-uh / keh", "Yes. / No."),
        ("Kajir!", "KAH-jeer", "Faster!"),
        ("Kajiren!", "KAH-jee-ren", "Slower!"),
        ("Mila!", "MEE-lah", "Four!"),
        ("Xepala!", "SHEH-pah-lah", "Thief!"),
        ("Revel?", "REH-vel", "Again?"),
        ("Ha belach?", "hah BEH-lakh", "In tune?")]):
        y=184-j*13
        text(12,y,name,10,True)
        text(96,y,sound,9)
        text(198,y,gloss,9)
    c.line(12,84,258,84)
    text(12,68,"Lir / sea      Mali / fire      Ven / wind      Tel / earth",9,True)
    text(12,52,"Aen / 1       Kir / 2       Mir / 3       Mila / 4",10)
    text(12,32,"Tap left. Tap right. Reach in silence.",11,True,"#146C64")
    text(12,16,"Call Mila! on the next left tap if you still have four.",9)
    c.restoreState()
c.save()
