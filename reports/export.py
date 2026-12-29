from html import escape
from io import BytesIO
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.shapes import Drawing
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph

def to_html(r: dict) -> str:
    body = "".join(f"<h2>{escape(h)}</h2>" + "".join(f"<p>{escape(t)}</p>" for t in ts)
                   for h, ts in r["sections"].items())
    charts = ""
    for title, data in r["charts"].items():
        top = max(data.values()) or 1
        charts += f"<h2>{escape(title)}</h2>" + "".join(
            f"<div>{escape(k)}: {v:.1f}<div style='background:#1d5fbf;height:10px;"
            f"width:{v / top * 100:.1f}%'></div></div>" for k, v in data.items())
    return (f"<!doctype html><meta charset='utf-8'><title>{r['title']}</title>"
            f"<body style='font-family:sans-serif;max-width:46em;margin:auto'>"
            f"<h1>{r['title']}</h1><p>{r['date']}</p>{body}{charts}")

def to_pdf(r: dict) -> bytes:
    st, buf = getSampleStyleSheet(), BytesIO()
    flow = [Paragraph(r["title"], st["Title"]), Paragraph(r["date"], st["Normal"])]
    for head, texts in r["sections"].items():
        flow.append(Paragraph(escape(head), st["Heading2"]))
        flow += [Paragraph(escape(t), st["BodyText"]) for t in texts]
    for title, data in r["charts"].items():
        d, c = Drawing(400, 180), VerticalBarChart()
        c.x, c.y, c.width, c.height = 40, 30, 340, 130
        c.data = [list(data.values())]
        c.categoryAxis.categoryNames = list(data)
        c.categoryAxis.labels.fontSize = 6
        c.valueAxis.valueMin = 0
        d.add(c)
        flow += [Paragraph(escape(title), st["Heading2"]), d]
    SimpleDocTemplate(buf, title=r["title"]).build(flow)
    return buf.getvalue()
