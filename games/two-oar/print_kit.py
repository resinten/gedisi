"""Run with Python 3 and ReportLab to make the two-page US Letter field kit."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from math import sin, cos, pi

c = Canvas("Two-Oar-Thief.pdf", pagesize=(612,792))
c.setTitle("Two Oar Thief | Gedisi field games")
ink, teal = "#152F40", "#116B69"


def label(x,y,s,size=11,font="Helvetica",color=ink,center=False):
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    assert c.stringWidth(s,font,size) <= (540 if center else 577-x), s
    (c.drawCentredString if center else c.drawString)(x,y,s)


def line(y):
    c.setStrokeColor(HexColor("#ACC3BF"))
    c.setLineWidth(.7)
    c.line(36,y,576,y)


def header(n):
    label(36,751,"G E D I S I    /    F I E L D   G A M E S                                    PLAYTEST   01     /     "+n,10,"Helvetica-Bold",teal)
    line(738)


header("1")
label(36,692,"Two Oar Thief",41,"Times-Bold")
label(36,666,"4-6 players   /   24 tiles   /   No caller, no fixed tempo",13,"Helvetica-Bold",teal)
sections = [
("Set the table",[
"Cut page two along the grid. Scatter all 24 tiles face up within reach. Start with empty",
"hands. Your hand is a face-up row on the table in front of you. Keep every tile reachable.",
"Win with four of one suit. Other tiles in your row are fine. Practice two empty cycles first."]),
("Left. Right. Reach.",[
"Tap left, tap right, then leave a silent beat. On that beat everyone touches one tile with",
"a left fingertip. A tile in the middle, a rival's row or your own row is fair game. You can pass.",
"Commit together. No switching. Touch first and slide only after you see the other fingers."]),
("One finger moves it. Two or more leave it.",[
"Alone on a tile? Slide it into your row. Alone on your own tile? It stays. A contested tile",
"stays exactly where it was, even with three hands on it. That is how you guard a tile.",
"Slide on the quiet beat and lift for the next tap. Slow together if needed. A late reach",
"misses. If a claim is unclear, leave that tile in place. Keep the pulse going."]),
("Count after all moves",[
"Check the whole table as the next left tap lands. Gaining a fourth while losing one of",
"that suit leaves three. All who finish together share the win. Call Mila! and stop.",
"If hands tangle or the beat falls apart, freeze play and restart with two empty cycles."]),
("Partners   /   4 or 6 players",[
"Sit opposite your partner. Both must reach four on the same beat. Six tiles per suit means",
"you need different suits. If just one of you makes four, slide the new fourth back to the",
"middle before the next reach. Try guarding your partner's third tile until you are both ready.",
"Two pairs finishing together share the win. Try a silent round once you know the rules."])]
y=626
for title,rows in sections:
    label(36,y,title,18,"Times-Bold")
    y-=20
    for row in rows:
        label(36,y,row,11.2)
        y-=15
    y-=18
line(y+9)
label(36,y-15,"Ha belach?    Does it feel right?                  Belach.    It does.",14,"Times-Italic",teal)
label(36,y-37,"Aen  /  one       Kir  /  two       Mir  /  three       Mila  /  four       Kir dor  /  two dozen",11)
assert y>70
c.showPage()
header("2")
label(36,703,"Two Oar Thief",26,"Times-Bold")
label(36,680,"Print single-sided on card stock. Cut 24 squares. Each column is one suit.",11)
suits=[("LIR","SEA","#135687"),("MALI","FIRE","#B33321"),("VEN","WIND","#006951"),("TEL","EARTH","#805109")]
for i,(name,meaning,color) in enumerate(suits):
    for j in range(6):
        c.saveState()
        c.translate(156+100*i,610-100*j)
        c.setStrokeColor(HexColor(color))
        c.setFillColor(HexColor(color))
        c.setLineWidth(1.4)
        c.roundRect(-45,-45,90,90,8,stroke=1,fill=0)
        for _ in range(2):
            label(0,28,name,14,"Helvetica-Bold",color,True)
            label(0,19,meaning,7,"Helvetica",color,True)
            c.rotate(180)
        c.setLineWidth(3.4)
        c.setLineCap(1)
        if i==0:
            for y in [-5,5]:
                c.lines([(x,y+4*sin(x*pi/18),x+1,y+4*sin((x+1)*pi/18)) for x in range(-27,27)])
        if i==1:
            p=c.beginPath()
            p.moveTo(-25,-12)
            for x,y in [(-18,6),(-10,-1),(0,15),(10,-1),(18,6),(25,-12)]:
                p.lineTo(x,y)
            c.drawPath(p,fill=1,stroke=0)
        if i==2:
            for sign in [-1,1]:
                c.line(-24*sign,4*sign,11*sign,4*sign)
                c.bezier(11*sign,4*sign,26*sign,4*sign,22*sign,17*sign,14*sign,12*sign)
        if i==3:
            for x in [-14,14]:
                c.rect(x-10,-10,20,20,stroke=0,fill=1)
        c.restoreState()
c.setStrokeColor(HexColor("#9BA8AA"))
c.setLineWidth(.45)
c.grid([106+100*i for i in range(5)],[60+100*i for i in range(7)])
label(306,36,"Lir and mali are field words. Ven and tel are trial carryovers from Take 2.",9,"Helvetica",ink,True)
c.save()
