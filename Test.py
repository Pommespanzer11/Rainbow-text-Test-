import webbrowser
import os

# Regenbogenfarben
farben = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]

# Text, der angezeigt werden soll
text = "Hello World"

# HTML erstellen
html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Regenbogen Text</title>
    <style>
        body {{
            background-color: black;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            font-size: 60px;
            font-family: Arial, sans-serif;
        }}
        span {{
            font-weight: bold;
        }}
    </style>
</head>
<body>
"""

# Text in Regenbogenfarben aufteilen
for i, buchstabe in enumerate(text):
    farbe = farben[i % len(farben)]
    html_content += f'<span style="color:{farbe}">{buchstabe}</span>'

html_content += """
</body>
</html>
"""

# Datei speichern
dateiname = "regenbogen.html"
with open(dateiname, "w", encoding="utf-8") as f:
    f.write(html_content)

# Datei im Browser öffnen
webbrowser.open(f"file://{os.path.abspath(dateiname)}")
