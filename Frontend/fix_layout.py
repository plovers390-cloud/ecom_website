import re
import glob

for file_path in ['e:/Ecom_website/Frontend/new_arrivals.html', 'e:/Ecom_website/Frontend/best_sellers.html']:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace the broken <a> image container with a proper <a> container that closes correctly.
    # The current broken code from BeautifulSoup looks like:
    # <a class="relative bg-gray-50 ..." href="product_detail.html">
    # <button ...>...</button>
    # <img .../>
    # </a></div>
    
    # Actually, it might be easier to use regex to find the product card and rewrite it.
    # Let's find the card block.
    pattern = re.compile(r'<div class="bg-white rounded-xl shadow-sm border p-4 hover:shadow-lg transition-shadow duration-300 flex flex-col h-full group relative">(.*?)<!-- Product Info -->', re.DOTALL)
    
    def fix_card_top(match):
        top_content = match.group(1)
        # Remove any </a></div> or similar garbage at the end
        top_content = re.sub(r'</a>\s*</div>\s*$', '', top_content)
        top_content = re.sub(r'</div>\s*$', '', top_content)
        
        # Fix the opening <a> which should be an <a> that wraps the image
        # we will ensure it starts with <a href=... and ends with </a>
        # Let's just find the href if it exists
        href_match = re.search(r'href="(product_detail\.html[^"]*)"', top_content)
        href = href_match.group(1) if href_match else 'product_detail.html'
        
        # Extract badge if any
        badge_match = re.search(r'(<span class="absolute top-2 left-2[^"]*".*?</span>)', top_content)
        badge = badge_match.group(1) if badge_match else ''
        
        # Extract button
        button_match = re.search(r'(<button class="absolute top-3 right-3[^"]*".*?</button>)', top_content, re.DOTALL)
        button = button_match.group(1) if button_match else ''
        
        # Extract img
        img_match = re.search(r'(<img[^>]+>)', top_content)
        img = img_match.group(1) if img_match else ''
        
        new_top = f"\n{badge}\n<!-- Image -->\n<div class=\"relative bg-gray-50 rounded-lg p-6 mb-4 flex justify-center items-center overflow-hidden h-48 block hover:shadow-md transition-shadow\">\n    {button}\n    <a href=\"{href}\" class=\"w-full h-full flex justify-center items-center\">\n        {img}\n    </a>\n</div>\n"
        return f'<div class="bg-white rounded-xl shadow-sm border p-4 hover:shadow-lg transition-shadow duration-300 flex flex-col h-full group relative">{new_top}<!-- Product Info -->' 
        
    content = pattern.sub(fix_card_top, content)
    
    # Fix m3"="" inside img alt (MacBook Pro 14" M3)
    content = content.replace('m3"=""', '')
    content = content.replace('OLED"=""', '')
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Fixed layout in {file_path}")
