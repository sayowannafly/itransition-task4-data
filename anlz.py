from flask import Flask
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import base64
import io
from anlz import clean_dataset, analyze_dataset

app = Flask(__name__)

info = {}

if os.path.exists('DATA1'):
    orders1, users1, books1 = clean_dataset('DATA1')
    info['DATA1'] = analyze_dataset(orders1, users1, books1, 'DATA1')
    daily1 = orders1.groupby('date')['paid_price'].sum().reset_index()
    info['DATA1']['chart'] = daily1

if os.path.exists('DATA2'):
    orders2, users2, books2 = clean_dataset('DATA2')
    info['DATA2'] = analyze_dataset(orders2, users2, books2, 'DATA2')
    daily2 = orders2.groupby('date')['paid_price'].sum().reset_index()
    info['DATA2']['chart'] = daily2

if os.path.exists('DATA3'):
    orders3, users3, books3 = clean_dataset('DATA3')
    info['DATA3'] = analyze_dataset(orders3, users3, books3, 'DATA3')
    daily3 = orders3.groupby('date')['paid_price'].sum().reset_index()
    info['DATA3']['chart'] = daily3

def make_chart(data, name):
    plt.figure(figsize=(8, 3))
    plt.plot(data['date'], data['paid_price'])
    plt.title(name)
    plt.xticks(rotation=45)
    img = io.BytesIO()
    plt.savefig(img, format='png')
    plt.close()
    img.seek(0)
    return base64.b64encode(img.getvalue()).decode()

@app.route('/')
def home():
    return '''
    <html>
    <head><title>DATA</title></head>
    <body>
    <h1>DATA</h1>
    <div>
        <button onclick="show('DATA1')">DATA1</button>
        <button onclick="show('DATA2')">DATA2</button>
        <button onclick="show('DATA3')">DATA3</button>
    </div>
    
    <div id="DATA1">
        <h2>DATA1</h2>
        <p>Users: ''' + str(info['DATA1']['unique_users']) + '''</p>
        <p>Author sets: ''' + str(info['DATA1']['unique_author_sets']) + '''</p>
        <p>Popular author: ''' + info['DATA1']['most_popular_author'] + '''</p>
        <p>Best buyer: ''' + str(info['DATA1']['best_customer']) + '''</p>
        <h3>Top days:</h3>
        <ul>
    '''
    
    html = home.__doc__
    
    for day in info['DATA1']['top_5_days']:
        html += f"<li>{day['date_str']}: ${day['paid_price']:.2f}</li>"
    
    html += '''
        </ul>
        <img src="data:image/png;base64,''' + make_chart(info['DATA1']['chart'], 'DATA1 Revenue') + '''">
    </div>
    
    <div id="DATA2" style="display:none;">
        <h2>DATA2</h2>
        <p>Users: ''' + str(info['DATA2']['unique_users']) + '''</p>
        <p>Author sets: ''' + str(info['DATA2']['unique_author_sets']) + '''</p>
        <p>Popular author: ''' + info['DATA2']['most_popular_author'] + '''</p>
        <p>Best buyer: ''' + str(info['DATA2']['best_customer']) + '''</p>
        <h3>Top days:</h3>
        <ul>
    '''
    
    for day in info['DATA2']['top_5_days']:
        html += f"<li>{day['date_str']}: ${day['paid_price']:.2f}</li>"
    
    html += '''
        </ul>
        <img src="data:image/png;base64,''' + make_chart(info['DATA2']['chart'], 'DATA2 Revenue') + '''">
    </div>
    
    <div id="DATA3" style="display:none;">
        <h2>DATA3</h2>
        <p>Users: ''' + str(info['DATA3']['unique_users']) + '''</p>
        <p>Author sets: ''' + str(info['DATA3']['unique_author_sets']) + '''</p>
        <p>Popular author: ''' + info['DATA3']['most_popular_author'] + '''</p>
        <p>Best buyer: ''' + str(info['DATA3']['best_customer']) + '''</p>
        <h3>Top days:</h3>
        <ul>
    '''
    
    for day in info['DATA3']['top_5_days']:
        html += f"<li>{day['date_str']}: ${day['paid_price']:.2f}</li>"
    
    html += '''
        </ul>
        <img src="data:image/png;base64,''' + make_chart(info['DATA3']['chart'], 'DATA3 Revenue') + '''">
    </div>
    
    <script>
    function show(name) {
        document.getElementById('DATA1').style.display = 'none';
        document.getElementById('DATA2').style.display = 'none';
        document.getElementById('DATA3').style.display = 'none';
        document.getElementById(name).style.display = 'block';
    }
    </script>
    </body>
    </html>
    '''
    return html

if __name__ == '__main__':
    app.run(port=5000)