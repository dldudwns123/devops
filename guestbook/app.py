import os
from flask import Flask, request, redirect, jsonify, render_template_string

app = Flask(__name__)
_memory_entries = []

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>{{ title }}</title></head>
<body>
  <h1>{{ title }}</h1>
  <form action="/add" method="post">
    <input type="text" name="name" placeholder="이름" required>
    <input type="text" name="message" placeholder="메시지" required>
    <button type="submit">등록</button>
  </form>
  <ul>
    {% for entry in entries %}
      <li><strong>{{ entry.name }}</strong>: {{ entry.message }}</li>
    {% endfor %}
  </ul>
</body>
</html>
"""

@app.route('/')
def index():
    title = os.environ.get('APP_TITLE', 'Guestbook')
    return render_template_string(HTML_TEMPLATE, title=title, entries=_memory_entries)

@app.route('/healthz')
def healthz():
    return jsonify({'status': 'ok'}), 200

@app.route('/readyz')
def readyz():
    return jsonify({'status': 'ready'}), 200

@app.route('/add', methods=['POST'])
def add_entry():
    name = request.form.get('name', '').strip()
    message = request.form.get('message', '').strip()
    if name and message:
        _memory_entries.append({'name': name, 'message': message})
    return redirect('/')

@app.route('/api/entries')
def api_entries():
    return jsonify({'count': len(_memory_entries), 'entries': _memory_entries}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
