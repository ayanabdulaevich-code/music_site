from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER) 

@app.route('/', methods=['GET','POST' ])
def index():
    if request.method== 'POST':
        if 'song' not in request.files:
            return redirect(request.url)
        
        file = request.files['song']

        if file.filename == '':
            return redirect(request.url)
        
        file.save(os.path.join(app.config['UPLOAD_FOLDER'],file.filename))


        return redirect(url_for('index'))
    

   
    songs = os.listdir(UPLOAD_FOLDER)
    return render_template('index.html',songs=songs)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLODER'], filename)

if __name__ == '__main__':
    app.run(debug=True)