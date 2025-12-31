
import os
import re

# Paths
base64_path = 'C:\\ReceiptHelper\\logo_base64.txt'
html_path = 'C:\\ReceiptHelper\\index.html'

try:
    # 1. Read the base64 string
    # Detected UTF-16 LE BOM (FF FE)
    with open(base64_path, "r", encoding='utf-16') as f:
        encoded_string = f.read().strip()

    # 2. Prepare HTML
    new_header_content = f'''<header class="header">
            <div class="brand-container">
                <img src="data:image/png;base64,{encoded_string}" alt="A+ English Logo" class="brand-logo">
                <div class="brand-subtext">A+ English (YHH Training Hub)</div>
            </div>
            <div class="receipt-label-container">
                <div class="receipt-title">RECEIPT</div>
            </div>
        </header>'''

    # 3. Read HTML
    with open(html_path, 'r', encoding='utf-8') as f:
        html_content = f.read()

    # 4. targeted Replace for the logo src
    # This will replace all instances of src="logo.png"
    new_html_content = html_content.replace('src="logo.png"', f'src="data:image/png;base64,{encoded_string}"')
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(new_html_content)
    print("Logo embedded successfully into all tabs.")

except Exception as e:
    print(f"An error occurred: {e}")
