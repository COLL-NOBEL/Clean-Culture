from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/activities')
def activities():
    return render_template('activities.html')

@app.route('/learn')
def learn():
    return render_template('learn.html')

@app.route('/recycling')
def recycling():
    return render_template('recycling.html')

@app.route('/shops')
def shops():
    return render_template('shops.html')

@app.route('/community')
def community():
    return render_template('community.html')

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
