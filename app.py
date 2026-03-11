from flask import Flask, render_template, request, send_from_directory, redirect, url_for
import os
from werkzeug.utils import secure_filename

UP = 'uploads'
os.makedirs(UP, exist_ok=True)

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        f = request.files.get('image')
        if f and f.filename:
            filename = secure_filename(f.filename)
            path = os.path.join(UP, filename)
            f.save(path)
            return redirect(url_for('index'))
    images = os.listdir(UP)
    return render_template('index.html', images=images)

@app.route('/uploads/<name>')
def uploads(name):
    return send_from_directory(UP, name)

@app.route('/delete/<name>')
def delete(name):
    try:
        os.remove(os.path.join(UP, name))
    except Exception:
        pass
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)




    
