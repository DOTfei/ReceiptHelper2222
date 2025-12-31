
import re

file_path = 'C:\\ReceiptHelper\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Header HTML to remove Base64 image
header_pattern = r'(<header class="header">).*?(</header>)'
header_replacement = r'''\1
            <div class="brand-name">
                A+ English (YHH Training Hub)
            </div>
            <div class="receipt-label-container">
                <div class="receipt-title">RECEIPT</div>
                <div class="logo-placeholder">LOGO</div>
            </div>
        \2'''

new_content = re.sub(header_pattern, header_replacement, content, flags=re.DOTALL)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Header reset successfully.")
