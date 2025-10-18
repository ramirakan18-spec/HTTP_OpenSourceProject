from flask import Flask, jsonify, render_template_string, send_from_directory
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TXT_PATH = os.path.join(BASE_DIR, 'opensource_info.txt')

@app.route('/')
def index():
    with open(TXT_PATH, 'r', encoding='utf-8') as f:
        content = f.read()
    template = '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <title>مشروع البرمجيات مفتوحة المصدر</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body { font-family: Arial, sans-serif; margin: 2rem; line-height: 1.6; background:#f9f9f9; }
    pre { background:#fff; padding:1rem; border-radius:8px; box-shadow:0 0 4px rgba(0,0,0,0.06); }
    header { margin-bottom:1rem; }
  </style>
</head>
<body>
  <header>
    <h1>مشروع البرمجيات مفتوحة المصدر</h1>
    <p>صفحة عرض المحتوى النصي وواجهة API بسيطة.</p>
  </header>
  <main>
    <pre>{{content}}</pre>
  </main>
</body>
</html>'''
    return render_template_string(template, content=content)

@app.route('/api/info')
def api_info():
    with open(TXT_PATH, 'r', encoding='utf-8') as f:
        content = f.read()
    return jsonify({"project": "Open Source Info", "content": content})

@app.route('/file/<path:filename>')
def files(filename):
    return send_from_directory(BASE_DIR, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
