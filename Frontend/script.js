document.addEventListener('DOMContentLoaded', () => {
    const searchBtn = document.getElementById('searchBtn');
    const searchOverlay = document.getElementById('searchOverlay');
    const searchInput = document.getElementById('searchInput');

    // Toggle search overlay when clicking search button
    searchBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        searchOverlay.classList.toggle('hidden');
        if (!searchOverlay.classList.contains('hidden')) {
            searchInput.focus();
        }
    
    // Search Suggestions Logic
    const searchSuggestions = document.getElementById('searchSuggestions');
    const validCategories = [
        { id: 'headphones', name: 'Headphones' },
        { id: 'laptops', name: 'Laptops' },
        { id: 'speakers', name: 'Speakers' },
        { id: 'monitors', name: 'Monitors' },
        { id: 'mouse', name: 'Mouse' },
        { id: 'keyboards', name: 'Keyboards' }
    ];

    if (searchInput && searchSuggestions) {
        searchInput.addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase().trim();
            searchSuggestions.innerHTML = '';
            
            if (query.length > 0) {
                const matches = validCategories.filter(cat => cat.name.toLowerCase().includes(query) || cat.id.includes(query));
                
                if (matches.length > 0) {
                    searchSuggestions.classList.remove('hidden');
                    matches.forEach(match => {
                        const li = document.createElement('li');
                        li.className = 'px-4 py-3 hover:bg-gray-50 cursor-pointer text-gray-800 border-b last:border-0 flex justify-between items-center';
                        li.innerHTML = `<div><span class="font-semibold">${match.name}</span> <span class="text-xs text-gray-500 ml-2">in Category</span></div> <svg class="w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path></svg>`;
                        li.addEventListener('click', () => {
                            window.location.href = `products.html?category=${match.id}`;
                        });
                        searchSuggestions.appendChild(li);
                    });
                } else {
                    searchSuggestions.classList.add('hidden');
                }
            } else {
                searchSuggestions.classList.add('hidden');
            }
        });

        // Handle Enter key
        searchInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                const query = e.target.value.toLowerCase().trim();
                if (query.length > 0) {
                    const matches = validCategories.filter(cat => cat.name.toLowerCase().includes(query) || cat.id.includes(query));
                    if (matches.length > 0) {
                         window.location.href = `products.html?category=${matches[0].id}`;
                    }
                }
            }
        });
    }
});

    // Close search overlay when clicking outside
    document.addEventListener('click', (e) => {
        if (!searchOverlay.contains(e.target) && !searchBtn.contains(e.target)) {
            searchOverlay.classList.add('hidden');
        }
    });

    // Prevent closing when clicking inside the overlay
    searchOverlay.addEventListener('click', (e) => {
        e.stopPropagation();
    });

    // Tab switching logic for search categories
    const categoryTabs = document.querySelectorAll('.category-tab');
    const categoryPanels = document.querySelectorAll('.category-panel');

    categoryTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            // Remove active classes from all tabs
            categoryTabs.forEach(t => {
                t.classList.remove('bg-white', 'font-bold', 'text-brandGreen', 'border-l-brandGreen');
                t.classList.add('text-gray-600', 'hover:bg-gray-100', 'border-l-transparent');
            });

            // Add active classes to clicked tab
            tab.classList.remove('text-gray-600', 'hover:bg-gray-100', 'border-l-transparent');
            tab.classList.add('bg-white', 'font-bold', 'text-brandGreen', 'border-l-brandGreen');

            // Hide all panels
            categoryPanels.forEach(panel => {
                panel.classList.add('hidden');
            });

            // Show target panel
            const targetId = tab.getAttribute('data-target');
            if(document.getElementById(targetId)) {
                document.getElementById(targetId).classList.remove('hidden');
            }
        });
    });
});
