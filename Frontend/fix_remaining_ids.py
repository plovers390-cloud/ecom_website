import re
import glob

for file_path in glob.glob('*.html'):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    content = content.replace('href="product_detail.html"><h3 class="font-bold text-lg text-gray-800 mb-2 leading-tight">MacBook Pro 14" M3</h3>', 'href="product_detail.html?id=macbook-pro-14"><h3 class="font-bold text-lg text-gray-800 mb-2 leading-tight">MacBook Pro 14" M3</h3>')
    content = re.sub(r'<a class="w-full h-full flex justify-center items-center" href="product_detail.html">\s*<img alt="MacBook Pro 14"', r'<a class="w-full h-full flex justify-center items-center" href="product_detail.html?id=macbook-pro-14">\n<img alt="MacBook Pro 14"', content)
    
    content = content.replace('href="product_detail.html"><h3 class="font-bold text-lg text-gray-800 mb-2 leading-tight">LG UltraGear 27" OLED</h3>', 'href="product_detail.html?id=lg-ultragear-27"><h3 class="font-bold text-lg text-gray-800 mb-2 leading-tight">LG UltraGear 27" OLED</h3>')
    content = re.sub(r'<a class="w-full h-full flex justify-center items-center" href="product_detail.html">\s*<img alt="LG UltraGear 27"', r'<a class="w-full h-full flex justify-center items-center" href="product_detail.html?id=lg-ultragear-27">\n<img alt="LG UltraGear 27"', content)

    content = content.replace('href="product_detail.html"><h3 class="font-bold text-lg text-gray-800 mb-2 leading-tight">Sonos Roam 2</h3>', 'href="product_detail.html?id=sonos-roam"><h3 class="font-bold text-lg text-gray-800 mb-2 leading-tight">Sonos Roam 2</h3>')
    content = re.sub(r'<a class="w-full h-full flex justify-center items-center" href="product_detail.html">\s*<img alt="Sonos Roam 2"', r'<a class="w-full h-full flex justify-center items-center" href="product_detail.html?id=sonos-roam">\n<img alt="Sonos Roam 2"', content)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
