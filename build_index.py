
import json
import re

def generate_app():
    # Read the original source (Old Version)
    with open(r'c:\ReceiptHelper\old_source.html', 'r', encoding='utf-8') as f:
        original_html = f.read()

    # --- Prepare Receipt Source (Identity) ---
    receipt_html = original_html

    # --- Prepare Invoice Source (Modified) ---
    invoice_html = original_html

    # 1. Change Title "RECEIPT" -> "INVOICE"
    # Target: <div class="receipt-title">RECEIPT</div>
    invoice_html = invoice_html.replace('<div class="receipt-title">RECEIPT</div>', '<div class="receipt-title">INVOICE</div>')
    
    # 2. Remove "Save Data to Sheet" Button
    # Target: <button class="btn btn-primary" id="btnSaveData" onclick="saveDataOnly()">Save Data to Sheet</button>
    invoice_html = re.sub(r'<button[^>]*id="btnSaveData"[^>]*>.*?</button>', '', invoice_html, flags=re.DOTALL)

    # 3. Remove "Upload JPEG to Drive" Button + Pencil Icon Container
    # Target: <div style="display: flex; gap: 5px; align-items: center; width: 100%;">...</div>
    # We look for the div containing 'btnSavePdf'
    invoice_html = re.sub(r'<div style="display: flex;[^"]*width: 100%;">\s*<button[^>]*id="btnSavePdf".*?</div>', '', invoice_html, flags=re.DOTALL)

    # --- Generate index.html ---
    # We use json.dumps to safely escape the HTML strings for embedding in JS
    receipt_js_string = json.dumps(receipt_html)
    invoice_js_string = json.dumps(invoice_html)

    index_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Receipt & Invoice Helper</title>
    <style>
        body {{ margin: 0; padding: 0; font-family: 'Segoe UI', sans-serif; background: #f3f4f6; overflow: hidden; height: 100vh; display: flex; flex-direction: column; }}
        
        /* Tab Navigation */
        .tabs {{
            display: flex;
            background: white;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            z-index: 10;
        }}
        
        .tab-btn {{
            flex: 1;
            padding: 15px;
            text-align: center;
            cursor: pointer;
            font-weight: 600;
            color: #6b7280;
            border-bottom: 3px solid transparent;
            transition: all 0.2s;
            background: none;
            border: none;
            font-size: 1rem;
        }}
        
        .tab-btn:hover {{ background: #f9fafb; }}
        
        .tab-btn.active {{
            color: #2563eb;
            border-bottom-color: #2563eb;
            background: #eff6ff;
        }}

        /* Iframe Containers */
        .content-area {{
            flex: 1;
            position: relative;
        }}

        iframe {{
            width: 100%;
            height: 100%;
            border: none;
            position: absolute;
            top: 0;
            left: 0;
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.2s;
        }}

        iframe.active {{
            opacity: 1;
            pointer-events: auto;
            z-index: 1;
        }}
    </style>
</head>
<body>

    <div class="tabs">
        <button class="tab-btn active" onclick="switchTab('receipt')">Receipt Generator</button>
        <button class="tab-btn" onclick="switchTab('invoice')">Invoice Generator</button>
    </div>

    <div class="content-area">
        <iframe id="frame-receipt" class="active"></iframe>
        <iframe id="frame-invoice"></iframe>
    </div>

    <script>
        // Inject the Source Codes
        const receiptSrc = {receipt_js_string};
        const invoiceSrc = {invoice_js_string};

        // Initialize Iframes
        const fReceipt = document.getElementById('frame-receipt');
        const fInvoice = document.getElementById('frame-invoice');

        // Check if srcdoc is supported (It is in modern browsers)
        if ('srcdoc' in document.createElement('iframe')) {{
            fReceipt.srcdoc = receiptSrc;
            fInvoice.srcdoc = invoiceSrc;
        }} else {{
            // Fallback for older browsers (Blob approach)
            const blobR = new Blob([receiptSrc], {{type: 'text/html'}});
            const blobI = new Blob([invoiceSrc], {{type: 'text/html'}});
            fReceipt.src = URL.createObjectURL(blobR);
            fInvoice.src = URL.createObjectURL(blobI);
        }}

        function switchTab(tab) {{
            // Update Buttons
            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            if(tab === 'receipt') document.querySelector('.tab-btn:nth-child(1)').classList.add('active');
            else document.querySelector('.tab-btn:nth-child(2)').classList.add('active');

            // Update Frames
            fReceipt.classList.remove('active');
            fInvoice.classList.remove('active');

            if(tab === 'receipt') fReceipt.classList.add('active');
            else fInvoice.classList.add('active');
        }}
    </script>
</body>
</html>
"""

    with open(r'c:\ReceiptHelper\index.html', 'w', encoding='utf-8') as f:
        f.write(index_content)
    
    print("Successfully generated index.html")

if __name__ == "__main__":
    generate_app()
