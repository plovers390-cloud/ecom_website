import re
import glob
import json
from bs4 import BeautifulSoup

# 1. Update products.js to include Featured products
with open('products.js', 'r', encoding='utf-8') as f:
    products_js = f.read()

featured_category = '''
    featured: {
        title: 'Featured Products',
        items: [
            {
                id: 'wireless-earbuds-featured',
                name: 'Wireless Earbuds',
                price: '₹7,469',
                img: 'wireless_earbuds_1780322159015.png',
                images: ['wireless_earbuds_1780322159015.png'],
                likes: 850, reviews: 320, rating: 4.6,
                description: 'High quality wireless earbuds with active noise cancellation.',
                features: ['Active Noise Cancellation', '24-hour battery', 'Water resistant', 'Touch controls']
            },
            {
                id: 'smartwatch-pro-featured',
                name: 'Smartwatch Pro',
                price: '₹16,517',
                img: 'smartwatch_pro_1780322175447.png',
                images: ['smartwatch_pro_1780322175447.png'],
                likes: 1200, reviews: 450, rating: 4.7,
                description: 'Advanced smartwatch with health tracking and seamless connectivity.',
                features: ['Heart rate monitor', 'OLED display', 'Built-in GPS', '5ATM water resistance']
            },
            {
                id: 'portable-bluetooth-speaker-featured',
                name: 'Portable Bluetooth Speaker',
                price: '₹10,707',
                img: 'bluetooth_speaker_1780322202670.png',
                images: ['bluetooth_speaker_1780322202670.png'],
                likes: 560, reviews: 125, rating: 4.6,
                description: 'Take your music anywhere with this rugged and waterproof portable speaker.',
                features: ['360 sound', 'IP67 waterproof', '12 hours playtime', 'Built-in mic for calls']
            },
            {
                id: 'gaming-mouse-featured',
                name: 'Gaming Mouse',
                price: '₹4,149',
                img: 'gaming_mouse_1780322218009.png',
                images: ['gaming_mouse_1780322218009.png'],
                likes: 950, reviews: 315, rating: 4.7,
                description: 'High-performance gaming mouse designed for esports.',
                features: ['16,000 DPI optical sensor', 'RGB lighting', 'Programmable buttons', 'Ergonomic design']
            }
        ]
    },
'''
if 'featured:' not in products_js:
    products_js = products_js.replace('const productData = {', 'const productData = {' + featured_category)
    with open('products.js', 'w', encoding='utf-8') as f:
        f.write(products_js)

# 2. Extract name -> id mapping
# We can use a simple regex to find id: '...', name: '...'
name_to_id = {}
matches = re.findall(r"id:\s*['\"]([^'\"]+)['\"],\s*name:\s*['\"]([^'\"]+)['\"]", products_js)
for id_val, name_val in matches:
    name_to_id[name_val.strip()] = id_val.strip()

# 3. Parse HTML files and map links
for file_path in glob.glob('*.html'):
    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')
    
    changed = False
    # Strategy: Find product containers and update links inside them
    # We know product cards usually have `data-purpose="product-card"` or are inside `.grid` with some structure.
    # Actually, we can just look for all `<a>` tags with `href="product_detail.html"` or `href="product_detail.html?id=..."`
    # and find the closest product name in their container.
    
    for a_tag in soup.find_all('a'):
        href = a_tag.get('href')
        if href and href.startswith('product_detail.html'):
            # find product name
            # Look inside the a_tag first (it might be the title link)
            title_str = a_tag.text.strip()
            
            if not title_str or title_str.lower() in ['buy now', 'shop now', 'view all', 'shop new', 'shop best sellers', 'browse now']:
                # Need to look outside. Find the closest common container.
                # Usually the parent `.group` or `.bg-white` container.
                container = a_tag.find_parent(class_="group")
                if not container:
                    container = a_tag.find_parent("div", class_="bg-white rounded-xl")
                if not container:
                    container = a_tag.find_parent("div", attrs={"data-purpose": "product-card"})
                
                if container:
                    # find h3
                    h3 = container.find('h3')
                    if h3:
                        title_str = h3.text.strip()
            
            if title_str and title_str in name_to_id:
                new_href = f"product_detail.html?id={name_to_id[title_str]}"
                if a_tag['href'] != new_href:
                    a_tag['href'] = new_href
                    changed = True

    if changed:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(str(soup))
        print(f"Updated {file_path}")
