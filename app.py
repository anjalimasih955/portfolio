from flask import Flask, render_template, send_file

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/resume')
def resume():
    return send_file('../../portfolio/sim.pdf', as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0' ,debug=True)
