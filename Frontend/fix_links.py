import re
import glob

def fix_html(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Fix nested <a> tags: <a href="product_detail.html"><img ...></a> inside another <a>
    content = re.sub(r'<a href="product_detail\.html">(<img[^>]+>)</a>', r'\1', content)
    
    # For index.html: Featured Products
    # Wrap image container and title
    if 'index.html' in file_path:
        content = re.sub(r'(<div\s+class="relative bg-gray-100[^"]*"[^>]*>\s*(?:<span[^>]*>[^<]*</span>\s*)?<img[^>]+>\s*</div>)', 
                         r'<a href="product_detail.html" class="block hover:opacity-80 transition-opacity">\1</a>', content)
        content = re.sub(r'(<h3 class="font-bold text-lg">)(.*?)(</h3>)', 
                         r'\1<a href="product_detail.html" class="hover:text-brandGreen">\2</a>\3', content)
        # For Shop Now button
        content = re.sub(r'<button class="w-full bg-brandGreen text-white py-2 rounded-sm font-semibold btn-hover">Shop\s*Now</button>',
                         r'<a href="product_detail.html" class="w-full bg-brandGreen text-white py-2 rounded-sm font-semibold btn-hover text-center inline-block">Shop Now</a>', content)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Fixed {file_path}")

for file_path in glob.glob('e:/Ecom_website/Frontend/*.html'):
    fix_html(file_path)
