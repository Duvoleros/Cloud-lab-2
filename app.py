from flask import Flask
current_time = "February 17, 2026"

app = Flask(__name__)

@app.route('/')
def home():
    return f'''
    <h1>Yury's Azure Web App Lab - Vilnius Tech</h1>
    <p>Basic Python Flask app deployed to Microsoft Azure App Service.</p>
    <p>Status: Running successfully on {current_time}!</p>
    <p>4th Year Bachelor's Graduate | Vilnius, Lithuania</p>
    '''

@app.route('/health')
def health():
    return {'status': 'healthy', 'service': 'Azure Web App Lab'}

@app.route('/about')
def about():
    return '''
    <h2>About This Lab</h2>
    <ul>
        <li>Framework: Flask (Python)</li>
        <li>Hosted on: Azure App Service</li>
        <li>Author: Yury, Vilnius Tech</li>
        <li>Lab Purpose: MS Azure Web App deployment demo</li>
    </ul>
    '''

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)
