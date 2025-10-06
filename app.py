from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/cv', methods=['POST'])
def tampil_cv():
    nama = request.form['nama']
    email = request.form['email']
    deskripsi = request.form['deskripsi']
    keahlian = request.form['keahlian']
    pengalaman = request.form['pengalaman']
    return render_template('cv.html', nama=nama, email=email, deskripsi=deskripsi, keahlian=keahlian, pengalaman=pengalaman)

if __name__ == '__main__':
    app.run(debug=True)
