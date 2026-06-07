import re
import glob

new_products_js = '''const productData = {
    headphones: {
        title: 'Headphones',
        items: [
            { 
                id: 'sony-wh-1000xm5', 
                name: 'Sony WH-1000XM5', 
                price: '₹28,884', 
                img: 'headphone_1_1780322945029.png', 
                images: ['headphone_1_1780322945029.png', 'headphone_1_1780322945029.png', 'headphone_1_1780322945029.png'],
                likes: 1205, reviews: 458, rating: 4.8,
                description: 'Industry-leading noise canceling with two processors and eight microphones for exceptional sound quality.',
                features: ['Auto NC Optimizer', 'Up to 30-hour battery life', 'Ultra-comfortable, lightweight design', 'Multipoint connection']
            },
            { 
                id: 'bose-qc45', 
                name: 'Bose QuietComfort 45', 
                price: '₹27,307', 
                img: 'headphone_1_1780322945029.png', 
                images: ['headphone_1_1780322945029.png', 'headphone_1_1780322945029.png', 'headphone_1_1780322945029.png'],
                likes: 980, reviews: 312, rating: 4.7,
                description: 'Iconic quiet, comfort, and sound. The perfect balance of quiet, comfort, and sound.',
                features: ['Acoustic Noise Cancelling', 'Aware Mode', 'High-fidelity audio', '24-hour battery life']
            },
            { 
                id: 'sennheiser-momentum-4', 
                name: 'Sennheiser Momentum 4', 
                price: '₹29,045', 
                img: 'headphone_1_1780322945029.png', 
                images: ['headphone_1_1780322945029.png', 'headphone_1_1780322945029.png', 'headphone_1_1780322945029.png'],
                likes: 650, reviews: 201, rating: 4.6,
                description: 'Experience superior sound and premium comfort with the Sennheiser Momentum 4 Wireless.',
                features: ['Sennheiser Signature Sound', 'Adaptive Noise Cancellation', '60-hour battery life', 'Customizable touch controls']
            },
            { 
                id: 'apple-airpods-max', 
                name: 'Apple AirPods Max', 
                price: '₹45,567', 
                img: 'headphone_1_1780322945029.png', 
                images: ['headphone_1_1780322945029.png', 'headphone_1_1780322945029.png', 'headphone_1_1780322945029.png'],
                likes: 2100, reviews: 890, rating: 4.9,
                description: 'A radically original composition. Over-ear headphones designed for an uncompromising fit.',
                features: ['High-fidelity audio', 'Active Noise Cancellation', 'Spatial audio with dynamic head tracking', 'Knit-mesh canopy and memory foam ear cushions']
            },
            { 
                id: 'jabra-elite-85h', 
                name: 'Jabra Elite 85h', 
                price: '₹20,667', 
                img: 'headphone_1_1780322945029.png', 
                images: ['headphone_1_1780322945029.png', 'headphone_1_1780322945029.png', 'headphone_1_1780322945029.png'],
                likes: 430, reviews: 156, rating: 4.5,
                description: 'Engineered for the best wireless calls and music experience with SmartSound.',
                features: ['SmartSound: Audio that automatically adapts', 'Smart Active Noise Cancellation', '36-hour battery (with ANC on)', 'Water and rain resistant']
            }
        ]
    },
    laptops: {
        title: 'Laptops',
        items: [
            { 
                id: 'macbook-pro-14', 
                name: 'MacBook Pro 14"', 
                price: '₹165,917', 
                img: 'laptop_1_1780322888720.png', 
                images: ['laptop_1_1780322888720.png', 'laptop_1_1780322888720.png', 'laptop_1_1780322888720.png'],
                likes: 3200, reviews: 1250, rating: 4.9,
                description: 'The most powerful MacBook Pro ever is here. With the blazing-fast M3 Pro or M3 Max chip.',
                features: ['Liquid Retina XDR display', 'Up to 18 hours of battery life', '1080p FaceTime HD camera', 'Studio-quality three-mic array']
            },
            { 
                id: 'dell-xps-13', 
                name: 'Dell XPS 13', 
                price: '₹99,517', 
                img: 'laptop_1_1780322888720.png', 
                images: ['laptop_1_1780322888720.png', 'laptop_1_1780322888720.png', 'laptop_1_1780322888720.png'],
                likes: 1800, reviews: 640, rating: 4.7,
                description: 'Our thinnest and lightest 13-inch XPS is tailored for a lifestyle on the move.',
                features: ['InfinityEdge display', 'Machined aluminum construction', 'Dual fans for performance', 'Up to 12 hours of battery']
            },
            { 
                id: 'asus-rog-zephyrus', 
                name: 'ASUS ROG Zephyrus', 
                price: '₹124,417', 
                img: 'laptop_1_1780322888720.png', 
                images: ['laptop_1_1780322888720.png', 'laptop_1_1780322888720.png', 'laptop_1_1780322888720.png'],
                likes: 1450, reviews: 520, rating: 4.8,
                description: 'Power meets portability in the versatile ROG Zephyrus. Excellent for gaming and creation.',
                features: ['AMD Ryzen 9 Processor', 'NVIDIA GeForce RTX GPU', '165Hz QHD Display', 'Liquid metal cooling']
            },
            { 
                id: 'hp-spectre-x360', 
                name: 'HP Spectre x360', 
                price: '₹116,117', 
                img: 'laptop_1_1780322888720.png', 
                images: ['laptop_1_1780322888720.png', 'laptop_1_1780322888720.png', 'laptop_1_1780322888720.png'],
                likes: 1100, reviews: 410, rating: 4.6,
                description: 'A 2-in-1 PC that automatically adjusts to your surroundings for the best on-screen experience.',
                features: ['360-degree hinge', 'OLED display option', 'HP Rechargeable MPP 2.0 Tilt Pen', 'Fingerprint reader']
            },
            { 
                id: 'lenovo-thinkpad-x1', 
                name: 'Lenovo ThinkPad X1', 
                price: '₹132,717', 
                img: 'laptop_1_1780322888720.png', 
                images: ['laptop_1_1780322888720.png', 'laptop_1_1780322888720.png', 'laptop_1_1780322888720.png'],
                likes: 950, reviews: 320, rating: 4.7,
                description: 'A premium, ultralight 14-inch business laptop designed for professionals.',
                features: ['Carbon-fiber chassis', 'Legendary ThinkPad keyboard', 'Built-in ThinkShield security', 'Wi-Fi 6E capabilities']
            }
        ]
    },
    speakers: {
        title: 'Speakers',
        items: [
            { 
                id: 'jbl-flip-6', 
                name: 'JBL Flip 6', 
                price: '₹10,785', 
                img: 'bluetooth_speaker_1780322202670.png', 
                images: ['bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png'],
                likes: 2400, reviews: 1100, rating: 4.8,
                description: 'Bold JBL Original Pro Sound in a waterproof, dustproof design.',
                features: ['IP67 waterproof and dustproof', '12 hours of playtime', 'PartyBoost compatible', 'USB-C charging protection']
            },
            { 
                id: 'ue-megaboom', 
                name: 'Ultimate Ears MEGABOOM', 
                price: '₹16,599', 
                img: 'bluetooth_speaker_1780322202670.png', 
                images: ['bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png'],
                likes: 1500, reviews: 680, rating: 4.7,
                description: 'A portable wireless Bluetooth speaker with 360-degree sound and deep bass.',
                features: ['360-degree sound', 'Waterproof and drop-proof', 'Up to 20-hour battery life', 'Magic button for one-touch music']
            },
            { 
                id: 'sonos-roam', 
                name: 'Sonos Roam', 
                price: '₹14,857', 
                img: 'bluetooth_speaker_1780322202670.png', 
                images: ['bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png'],
                likes: 1200, reviews: 450, rating: 4.6,
                description: 'The portable smart speaker for all your listening adventures.',
                features: ['Wi-Fi and Bluetooth streaming', 'Apple AirPlay 2 compatible', '10 hours of play time', 'Drop-resistant and waterproof (IP67)']
            },
            { 
                id: 'bose-soundlink-flex', 
                name: 'Bose SoundLink Flex', 
                price: '₹12,367', 
                img: 'bluetooth_speaker_1780322202670.png', 
                images: ['bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png'],
                likes: 1800, reviews: 720, rating: 4.8,
                description: 'The SoundLink Flex Bluetooth speaker is the perfect musical sidekick with a rugged design.',
                features: ['PositionIQ technology', 'Waterproof and dustproof', 'Up to 12 hours per charge', 'Built-in microphone']
            },
            { 
                id: 'marshall-emberton', 
                name: 'Marshall Emberton', 
                price: '₹14,109', 
                img: 'bluetooth_speaker_1780322202670.png', 
                images: ['bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png', 'bluetooth_speaker_1780322202670.png'],
                likes: 950, reviews: 310, rating: 4.5,
                description: 'Emberton is a compact portable speaker with the loud and vibrant sound only Marshall can deliver.',
                features: ['True Stereophonic multi-directional sound', '20+ hours of portable playtime', 'Roadworthy design with IPX7 rating', 'Multi-directional control knob']
            }
        ]
    },
    monitors: {
        title: 'Monitors',
        items: [
            { 
                id: 'lg-ultragear-27', 
                name: 'LG UltraGear 27"', 
                price: '₹33,117', 
                img: 'monitor_1_1780322904482.png', 
                images: ['monitor_1_1780322904482.png', 'monitor_1_1780322904482.png', 'monitor_1_1780322904482.png'],
                likes: 890, reviews: 340, rating: 4.7,
                description: 'A gaming monitor built for victory. Features Nano IPS 1ms response time.',
                features: ['27-inch QHD display', '144Hz refresh rate', 'NVIDIA G-SYNC Compatible', 'HDR 10 support']
            },
            { 
                id: 'dell-ultrasharp-32', 
                name: 'Dell UltraSharp 32"', 
                price: '₹66,317', 
                img: 'monitor_1_1780322904482.png', 
                images: ['monitor_1_1780322904482.png', 'monitor_1_1780322904482.png', 'monitor_1_1780322904482.png'],
                likes: 650, reviews: 210, rating: 4.8,
                description: 'Experience true color reproduction and wide viewing angles on a 32-inch 4K monitor.',
                features: ['4K UHD resolution', 'USB-C hub connectivity', 'ComfortView Plus', 'InfinityEdge bezels']
            },
            { 
                id: 'samsung-odyssey-g7', 
                name: 'Samsung Odyssey G7', 
                price: '₹58,099', 
                img: 'monitor_1_1780322904482.png', 
                images: ['monitor_1_1780322904482.png', 'monitor_1_1780322904482.png', 'monitor_1_1780322904482.png'],
                likes: 1200, reviews: 450, rating: 4.9,
                description: 'Curve your reality. The 1000R curvature matches the human eye for maximum immersion.',
                features: ['1000R curved screen', '240Hz refresh rate', 'QLED technology', 'Core lighting design']
            },
            { 
                id: 'asus-proart', 
                name: 'ASUS ProArt Display', 
                price: '₹24,817', 
                img: 'monitor_1_1780322904482.png', 
                images: ['monitor_1_1780322904482.png', 'monitor_1_1780322904482.png', 'monitor_1_1780322904482.png'],
                likes: 450, reviews: 120, rating: 4.6,
                description: 'Designed for creative professionals, offering superb color accuracy.',
                features: ['100% sRGB and 100% Rec. 709 color gamut', 'Calman Verified', 'Ergonomic stand', 'ProArt Preset and Palette']
            },
            { 
                id: 'benq-pd2700u', 
                name: 'BenQ PD2700U', 
                price: '₹41,417', 
                img: 'monitor_1_1780322904482.png', 
                images: ['monitor_1_1780322904482.png', 'monitor_1_1780322904482.png', 'monitor_1_1780322904482.png'],
                likes: 320, reviews: 95, rating: 4.5,
                description: '4K HDR monitor for designers with AQCOLOR technology for accurate reproduction.',
                features: ['4K UHD resolution', 'DualView function', 'Darkroom, CAD/CAM, and Animation modes', 'KVM Switch']
            }
        ]
    },
    mouse: {
        title: 'Mouse',
        items: [
            { 
                id: 'logitech-mx-master-3s', 
                name: 'Logitech MX Master 3S', 
                price: '₹8,217', 
                img: 'gaming_mouse_1780322218009.png', 
                images: ['gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png'],
                likes: 4500, reviews: 2100, rating: 4.9,
                description: 'An iconic mouse remastered for ultimate tactility, performance, and flow.',
                features: ['8,000 DPI track-on-glass sensor', 'Quiet Clicks', 'MagSpeed scrolling', 'Ergonomic silhouette']
            },
            { 
                id: 'razer-deathadder-v3', 
                name: 'Razer DeathAdder V3', 
                price: '₹5,809', 
                img: 'gaming_mouse_1780322218009.png', 
                images: ['gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png'],
                likes: 2100, reviews: 850, rating: 4.7,
                description: 'Ultra-lightweight ergonomic esports mouse.',
                features: ['59g Ultra-lightweight', 'Focus Pro 30K Optical Sensor', 'Optical Mouse Switches Gen-3', 'Ergonomic form factor']
            },
            { 
                id: 'steelseries-rival-5', 
                name: 'SteelSeries Rival 5', 
                price: '₹4,979', 
                img: 'gaming_mouse_1780322218009.png', 
                images: ['gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png'],
                likes: 1200, reviews: 410, rating: 4.6,
                description: 'Precision gaming mouse engineered for all PC games.',
                features: ['9 programmable buttons', 'TrueMove Air precision optical sensor', '85g competitive weight', 'Brilliant PrismSync lighting']
            },
            { 
                id: 'corsair-dark-core', 
                name: 'Corsair Dark Core', 
                price: '₹6,639', 
                img: 'gaming_mouse_1780322218009.png', 
                images: ['gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png'],
                likes: 890, reviews: 320, rating: 4.5,
                description: 'Pro RGB wireless gaming mouse with SLIPSTREAM technology.',
                features: ['SLIPSTREAM WIRELESS technology', '18,000 DPI optical sensor', 'Interchangeable side grips', 'Qi wireless charging']
            },
            { 
                id: 'logitech-g-pro-x', 
                name: 'Logitech G Pro X', 
                price: '₹12,449', 
                img: 'gaming_mouse_1780322218009.png', 
                images: ['gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png', 'gaming_mouse_1780322218009.png'],
                likes: 3100, reviews: 1400, rating: 4.8,
                description: 'The lightest PRO mouse ever, designed with esports professionals.',
                features: ['Under 63 grams', 'HERO 25K Sensor', 'LIGHTSPEED wireless', 'Zero-additive PTFE feet']
            }
        ]
    },
    keyboards: {
        title: 'Keyboards',
        items: [
            { 
                id: 'keychron-q1-pro', 
                name: 'Keychron Q1 Pro', 
                price: '₹16,517', 
                img: 'keyboard_1_1780322927267.png', 
                images: ['keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png'],
                likes: 1800, reviews: 560, rating: 4.8,
                description: 'A full metal QMK/VIA wireless custom mechanical keyboard.',
                features: ['75% layout', 'Bluetooth 5.1 & Type-C wired', 'Hot-swappable', 'Double-gasket design']
            },
            { 
                id: 'logitech-g915-tkl', 
                name: 'Logitech G915 TKL', 
                price: '₹19,089', 
                img: 'keyboard_1_1780322927267.png', 
                images: ['keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png'],
                likes: 2200, reviews: 890, rating: 4.7,
                description: 'A breakthrough in design and engineering with pro-grade wireless.',
                features: ['LIGHTSPEED wireless', 'Low-profile mechanical switches', 'LIGHTSYNC RGB', 'Aircraft-grade aluminum alloy']
            },
            { 
                id: 'razer-huntsman-mini', 
                name: 'Razer Huntsman Mini', 
                price: '₹9,959', 
                img: 'keyboard_1_1780322927267.png', 
                images: ['keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png'],
                likes: 1500, reviews: 450, rating: 4.6,
                description: 'Dominate on a different scale with the Razer Huntsman Mini.',
                features: ['60% form factor', 'Razer Optical Switches', 'Doubleshot PBT Keycaps', 'Onboard memory and lighting presets']
            },
            { 
                id: 'corsair-k70-rgb', 
                name: 'Corsair K70 RGB', 
                price: '₹13,279', 
                img: 'keyboard_1_1780322927267.png', 
                images: ['keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png'],
                likes: 1200, reviews: 340, rating: 4.7,
                description: 'The CORSAIR K70 RGB PRO mechanical gaming keyboard delivers performance.',
                features: ['CHERRY MX mechanical switches', 'AXON hyper-processing technology', 'Durable aluminum frame', 'Dynamic per-key RGB backlighting']
            },
            { 
                id: 'nuphy-air75', 
                name: 'NuPhy Air75', 
                price: '₹10,785', 
                img: 'keyboard_1_1780322927267.png', 
                images: ['keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png', 'keyboard_1_1780322927267.png'],
                likes: 950, reviews: 210, rating: 4.8,
                description: 'An innovative 75% ultra-slim wireless mechanical keyboard.',
                features: ['Ultra-slim design', 'Hot-swappable low-profile switches', 'Mac & Windows compatibility', 'Up to 48 hours battery life']
            }
        ]
    }
};

// Add a helper function to find any product by ID easily
function getProductById(id) {
    for (const cat in productData) {
        const found = productData[cat].items.find(item => item.id === id);
        if (found) return found;
    }
    return null;
}

// We only want the DOMContentLoaded for products.html, 
// so we check if the container exists.
document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('products-container');
    if (!container) return; // Not on the products page

    const urlParams = new URLSearchParams(window.location.search);
    let category = urlParams.get('category') || 'laptops';
    
    if (!productData[category]) {
        category = 'laptops';
    }

    const data = productData[category];
    
    document.title = `${data.title} - NexCart`;
    const bc = document.getElementById('breadcrumb-category');
    if(bc) bc.textContent = data.title;
    const ct = document.getElementById('category-title');
    if(ct) ct.textContent = data.title;
    const rc = document.getElementById('results-count');
    if(rc) rc.textContent = `Showing ${data.items.length} results`;

    const sidebarLinks = document.querySelectorAll('.sidebar-link');
    sidebarLinks.forEach(link => {
        if (link.getAttribute('data-cat') === category) {
            link.classList.add('bg-brandGreen', 'text-white');
            link.classList.remove('text-gray-600', 'hover:bg-gray-50', 'hover:text-brandGreen');
        }
    });

    container.innerHTML = ''; 

    data.items.forEach(item => {
        let starsHtml = '';
        for (let i=1; i<=5; i++) {
            if (i <= Math.floor(item.rating)) {
                starsHtml += `<svg class="w-4 h-4 text-yellow-400 fill-current" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"/></svg>`;
            } else {
                starsHtml += `<svg class="w-4 h-4 text-gray-300 fill-current" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"/></svg>`;
            }
        }

        const card = `
            <div class="bg-white rounded-xl shadow-sm border p-4 hover:shadow-lg transition-shadow duration-300 flex flex-col h-full group">
                <a href="product_detail.html?id=${item.id}" class="relative bg-gray-50 rounded-lg p-6 mb-4 flex justify-center items-center overflow-hidden h-48 block">
                    <button class="absolute top-3 right-3 text-gray-400 hover:text-red-500 transition-colors bg-white p-2 rounded-full shadow-sm z-10" onclick="event.preventDefault();">
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"></path></svg>
                    </button>
                    <img src="./image/${item.img}" alt="${item.name}" class="object-contain max-h-full mix-blend-multiply group-hover:scale-105 transition-transform duration-500">
                </a>

                <div class="flex-1 flex flex-col">
                    <a href="product_detail.html?id=${item.id}">
                        <h3 class="font-bold text-lg text-gray-800 mb-1 leading-tight hover:text-brandGreen">${item.name}</h3>
                    </a>
                    <div class="flex items-center space-x-1 mb-2">
                        ${starsHtml}
                        <span class="text-xs text-gray-500 ml-2">(${item.reviews} reviews)</span>
                    </div>
                    
                    <div class="text-xs text-gray-500 mb-4 flex items-center space-x-4">
                        <span class="flex items-center"><svg class="w-3 h-3 mr-1 text-red-500 fill-current" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M3.172 5.172a4 4 0 015.656 0L10 6.343l1.172-1.171a4 4 0 115.656 5.656L10 17.657l-6.828-6.829a4 4 0 010-5.656z" clip-rule="evenodd"/></svg> ${item.likes} likes</span>
                        <span class="text-green-600 font-semibold">In Stock</span>
                    </div>

                    <div class="mt-auto">
                        <div class="text-xl font-black text-brandDark mb-4">${item.price}</div>
                        
                        <div class="flex flex-col space-y-2">
                            <button class="w-full bg-brandGreen hover:bg-green-600 text-white font-bold py-2.5 px-4 rounded-lg transition-colors flex justify-center items-center">
                                <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path></svg>
                                Buy Now
                            </button>
                            <button class="w-full border-2 border-brandGreen text-brandGreen hover:bg-green-50 font-bold py-2.5 px-4 rounded-lg transition-colors flex justify-center items-center">
                                <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z"></path></svg>
                                Add to Cart
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        `;
        container.innerHTML += card;
    });
});
'''

with open('e:/Ecom_website/Frontend/products.js', 'w', encoding='utf-8') as f:
    f.write(new_products_js)
print("Re-wrote products.js with detailed data and dynamic routing.")

with open('e:/Ecom_website/Frontend/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

head = re.search(r'<head>.*?</head>', content, re.DOTALL).group(0)
header = re.search(r'<!-- BEGIN: MainHeader -->.*?<!-- END: MainHeader -->', content, re.DOTALL).group(0)
footer = re.search(r'<!-- BEGIN: Footer -->.*?<!-- END: Footer -->', content, re.DOTALL).group(0)

product_detail_template = '''<!DOCTYPE html>
<html lang="en">
{{HEAD}}
<body class="font-sans antialiased bg-gray-50 flex flex-col min-h-screen">
    {{HEADER}}

    <!-- Main Content -->
    <div class="flex-grow container mx-auto px-4 py-12 max-w-7xl">
        <!-- Breadcrumbs -->
        <nav class="text-sm text-gray-500 mb-8">
            <a href="index.html" class="hover:text-brandGreen">Home</a> &gt; 
            <a href="products.html" class="hover:text-brandGreen">Products</a> &gt; 
            <span id="breadcrumb-product" class="text-brandDark font-semibold">Product Details</span>
        </nav>

        <div class="bg-white rounded-2xl shadow-sm border p-6 md:p-10 flex flex-col md:flex-row gap-12" id="product-container">
            <!-- Left: Image Gallery -->
            <div class="w-full md:w-1/2">
                <div class="bg-gray-50 rounded-xl p-8 mb-4 flex items-center justify-center h-96 border">
                    <img id="main-product-image" src="" alt="Product Image" class="max-h-full object-contain mix-blend-multiply">
                </div>
                <div class="flex space-x-4 justify-center" id="thumbnail-container">
                    <!-- Thumbnails injected via JS -->
                </div>
            </div>

            <!-- Right: Details -->
            <div class="w-full md:w-1/2 flex flex-col">
                <h1 id="product-title" class="text-3xl md:text-4xl font-black text-gray-900 mb-2">Product Title</h1>
                
                <div class="flex items-center space-x-4 mb-4">
                    <div class="flex items-center" id="product-stars">
                        <!-- Stars -->
                    </div>
                    <span id="product-reviews" class="text-brandGreen font-semibold hover:underline cursor-pointer">0 Reviews</span>
                </div>

                <div class="text-4xl font-black text-brandDark mb-6" id="product-price">₹0</div>

                <div class="mb-6">
                    <h3 class="text-lg font-bold mb-2">Description</h3>
                    <p id="product-desc" class="text-gray-600 leading-relaxed">
                        Description goes here.
                    </p>
                </div>

                <div class="mb-8">
                    <h3 class="text-lg font-bold mb-2">Key Features</h3>
                    <ul id="product-features" class="list-disc pl-5 text-gray-600 space-y-1">
                        <!-- Features -->
                    </ul>
                </div>

                <!-- Action Buttons -->
                <div class="mt-auto flex flex-col sm:flex-row gap-4">
                    <button class="flex-1 bg-brandDark hover:bg-black text-white font-bold py-4 px-8 rounded-lg transition-colors flex justify-center items-center text-lg">
                        <svg class="w-5 h-5 mr-2 text-yellow-400" fill="currentColor" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"/></svg>
                        Buy Now
                    </button>
                    <button class="flex-1 bg-brandGreen hover:bg-green-600 text-white font-bold py-4 px-8 rounded-lg transition-colors flex justify-center items-center text-lg shadow-lg hover:shadow-xl">
                        <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z"></path></svg>
                        Add to Cart
                    </button>
                </div>
            </div>
        </div>
    </div>

    {{FOOTER}}
    <!-- Need to load products.js first to get data, then script.js -->
    <script src="products.js"></script>
    <script src="script.js"></script>
    <script>
        document.addEventListener('DOMContentLoaded', () => {
            const urlParams = new URLSearchParams(window.location.search);
            let productId = urlParams.get('id');
            
            if (!productId) productId = 'macbook-pro-14';
            
            const product = getProductById(productId);
            
            if (product) {
                document.title = product.name + " - NexCart";
                document.getElementById('breadcrumb-product').textContent = product.name;
                document.getElementById('product-title').textContent = product.name;
                document.getElementById('product-price').textContent = product.price;
                document.getElementById('product-desc').textContent = product.description;
                document.getElementById('product-reviews').textContent = product.reviews + " Reviews";
                
                const mainImg = document.getElementById('main-product-image');
                mainImg.src = "./image/" + product.img;
                
                const thumbContainer = document.getElementById('thumbnail-container');
                product.images.forEach((imgSrc, index) => {
                    const thumb = document.createElement('div');
                    // JavaScript template literal here, completely safe now.
                    thumb.className = `w-20 h-20 border-2 rounded-lg p-2 cursor-pointer transition ${index === 0 ? 'border-brandGreen' : 'border-gray-200 hover:border-brandGreen'}`;
                    thumb.innerHTML = `<img src="./image/${imgSrc}" class="w-full h-full object-contain mix-blend-multiply">`;
                    thumb.onclick = () => {
                        mainImg.src = "./image/" + imgSrc;
                        Array.from(thumbContainer.children).forEach(c => c.className = 'w-20 h-20 border-2 rounded-lg p-2 cursor-pointer transition border-gray-200 hover:border-brandGreen');
                        thumb.className = 'w-20 h-20 border-2 rounded-lg p-2 cursor-pointer transition border-brandGreen';
                    };
                    thumbContainer.appendChild(thumb);
                });

                let starsHtml = '';
                for (let i=1; i<=5; i++) {
                    if (i <= Math.floor(product.rating)) {
                        starsHtml += `<svg class="w-5 h-5 text-yellow-400 fill-current" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"/></svg>`;
                    } else {
                        starsHtml += `<svg class="w-5 h-5 text-gray-300 fill-current" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"/></svg>`;
                    }
                }
                document.getElementById('product-stars').innerHTML = starsHtml;

                const fList = document.getElementById('product-features');
                product.features.forEach(f => {
                    fList.innerHTML += `<li>${f}</li>`;
                });
            } else {
                document.getElementById('product-container').innerHTML = "<h2 class='text-2xl text-red-500'>Product not found.</h2>";
            }
        });
    </script>
</body>
</html>
'''

product_detail_html = product_detail_template.replace('{{HEAD}}', head).replace('{{HEADER}}', header).replace('{{FOOTER}}', footer)

with open('e:/Ecom_website/Frontend/product_detail.html', 'w', encoding='utf-8') as f:
    f.write(product_detail_html)
print("Generated product_detail.html.")

target_files = ['e:/Ecom_website/Frontend/index.html', 'e:/Ecom_website/Frontend/new_arrivals.html', 'e:/Ecom_website/Frontend/best_sellers.html']

for file_path in target_files:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        content = content.replace('href="#" class="flex items-center space-x-3 group', 'href="product_detail.html" class="flex items-center space-x-3 group')
        
        if 'new_arrivals' in file_path or 'best_sellers' in file_path:
            content = re.sub(r'(<h3 class="font-bold text-lg text-gray-800 mb-[^"]*">)(.*?)(</h3>)', 
                             r'<a href="product_detail.html" class="hover:text-brandGreen">\1\2\3</a>', content)
            content = re.sub(r'(<div class="relative bg-gray-50 rounded-lg p-6 mb-4 flex justify-center items-center overflow-hidden h-48">)',
                             r'<a href="product_detail.html" class="relative bg-gray-50 rounded-lg p-6 mb-4 flex justify-center items-center overflow-hidden h-48 block hover:shadow-md transition-shadow">',
                             content)
            content = re.sub(r'(<img src="\./image/[^"]+" alt="[^"]+" class="object-contain max-h-full mix-blend-multiply group-hover:scale-105 transition-transform duration-500">)',
                             r'<a href="product_detail.html">\1</a>', content)
            
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated product links in {file_path.split('/')[-1]}")
    except Exception as e:
        print(f"Could not update {file_path}: {e}")
