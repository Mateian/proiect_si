from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
	return render_template('index.html')

@app.route('/testingroute')
def testing_route():
	return 'Testing route'

@app.route('/hello/<name>')
def hello(name):
	return render_template('controller.html', name=name)

if __name__ == '__main__':
	app.run(debug=True, host='0.0.0.0')
