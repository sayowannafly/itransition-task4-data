from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Book Analytics</title>
    <style>
        body { font-family: Arial; margin: 40px; background: #f5f5f5; }
        .header { background: #2c3e50; color: white; padding: 20px; border-radius: 10px; }
        .tabs { display: flex; margin: 20px 0; }
        .tab { padding: 10px 20px; background: #34495e; color: white; cursor: pointer; margin-right: 5px; }
        .tab.active { background: #1abc9c; }
        .content { background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .metrics { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin: 20px 0; }
        .metric { background: #ecf0f1; padding: 15px; border-radius: 8px; text-align: center; }
        .metric-value { font-size: 24px; font-weight: bold; color: #2c3e50; }
        .metric-label { color: #7f8c8d; }
        .top-days { background: #f8f9fa; padding: 15px; border-radius: 8px; margin: 20px 0; }
    </style>
    <script>
        function showTab(tabName) {
            document.querySelectorAll('.tab-content').forEach(tab => {
                tab.style.display = 'none';
            });
            document.getElementById(tabName).style.display = 'block';
            document.querySelectorAll('.tab').forEach(tab => {
                tab.classList.remove('active');
            });
            event.target.classList.add('active');
        }
    </script>
</head>
<body>
    <div class="header">
        <h1>Book Store Analytics</h1>
        <p>Task 4_DATA</p>
    </div>
    
    <div class="tabs">
        <div class="tab active" onclick="showTab('data1')">DATA1</div>
        <div class="tab" onclick="showTab('data2')">DATA2</div>
        <div class="tab" onclick="showTab('data3')">DATA3</div>
    </div>
    
    <div id="data1" class="content tab-content">
        <h2>DATA1</h2>
        <div class="metrics">
            <div class="metric">
                <div class="metric-value">477</div>
                <div class="metric-label">Users</div>
            </div>
            <div class="metric">
                <div class="metric-value">325</div>
                <div class="metric-label">Author Sets</div>
            </div>
            <div class="metric">
                <div class="metric-value">$170,037</div>
                <div class="metric-label">Revenue</div>
            </div>
        </div>
        
        <div class="top-days">
            <h3>Top 5 Days</h3>
            <ol>
                <li>2024-12-17: $37,094</li>
                <li>2025-06-24: $20,876</li>
                <li>2024-08-28: $17,712</li>
                <li>2025-03-19: $14,250</li>
                <li>2024-07-15: $7,470</li>
            </ol>
        </div>
        
        <div>
            <h3>Popular Author</h3>
            <p><strong>Asa Rogahn</strong> (15 books)</p>
        </div>
        
        <div>
            <h3>Best Buyer</h3>
            <p>User ID: <strong>45800</strong> ($37,050)</p>
        </div>
    </div>
    
    <div id="data2" class="content tab-content" style="display:none;">
        <h2>DATA2</h2>
        <div class="metrics">
            <div class="metric">
                <div class="metric-value">387</div>
                <div class="metric-label">Users</div>
            </div>
            <div class="metric">
                <div class="metric-value">293</div>
                <div class="metric-label">Author Sets</div>
            </div>
            <div class="metric">
                <div class="metric-value">$144,502</div>
                <div class="metric-label">Revenue</div>
            </div>
        </div>
        
        <div class="top-days">
            <h3>Top 5 Days</h3>
            <ol>
                <li>2024-09-12: $25,169</li>
                <li>2024-06-30: $12,075</li>
                <li>2024-05-23: $8,655</li>
                <li>2024-12-27: $7,250</li>
                <li>2024-12-19: $6,975</li>
            </ol>
        </div>
        
        <div>
            <h3>Popular Author</h3>
            <p><strong>Lakita Brown</strong> (10 books)</p>
        </div>
        
        <div>
            <h3>Best Buyer</h3>
            <p>User ID: <strong>54190</strong> ($24,770)</p>
        </div>
    </div>
    
    <div id="data3" class="content tab-content" style="display:none;">
        <h2>DATA3</h2>
        <div class="metrics">
            <div class="metric">
                <div class="metric-value">410</div>
                <div class="metric-label">Users</div>
            </div>
            <div class="metric">
                <div class="metric-value">268</div>
                <div class="metric-label">Author Sets</div>
            </div>
            <div class="metric">
                <div class="metric-value">$113,750</div>
                <div class="metric-label">Revenue</div>
            </div>
        </div>
        
        <div class="top-days">
            <h3>Top 5 Days</h3>
            <ol>
                <li>2024-07-26: $37,750</li>
                <li>2024-10-13: $10,300</li>
                <li>2024-08-29: $9,002</li>
                <li>2024-12-27: $7,322</li>
                <li>2025-01-23: $6,360</li>
            </ol>
        </div>
        
        <div>
            <h3>Popular Author</h3>
            <p><strong>Prof. Remedios Powlowski</strong> (15 books)</p>
        </div>
        
        <div>
            <h3>Best Buyer</h3>
            <p>User ID: <strong>50286</strong> ($37,750)</p>
        </div>
    </div>
    
    <div style="margin-top: 40px; text-align: center; color: #7f8c8d;">
        <p>Task 4_DATA | Flask</p>
    </div>
</body>
</html>
"""

@app.route('/')
def dashboard():
    return render_template_string(HTML)

if __name__ == '__main__':
    app.run(debug=True, port=5000)