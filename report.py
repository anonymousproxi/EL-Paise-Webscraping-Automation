from jinja2 import Template

def generate_report(spanish,english):

    html="""
    <html>
    <head><title>Automation Report</title></head>
    <body>
    <h1>El Pais Automation Test Report</h1>

    <h2>Spanish Titles</h2>
    <ul>
    {% for t in spanish %}
    <li>{{t}}</li>
    {% endfor %}
    </ul>

    <h2>English Titles</h2>
    <ul>
    {% for t in english %}
    <li>{{t}}</li>
    {% endfor %}
    </ul>

    </body>
    </html>
    """

    template = Template(html)
    output = template.render(spanish=spanish,english=english)

    with open("report.html","w",encoding="utf-8") as f:
        f.write(output)