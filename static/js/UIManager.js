class UIManager {
    constructor(mapManager) {
        this.mapManager = mapManager;
        this.sidebar = document.getElementById('sidebar');
        this.initEvents();
    }

    initEvents() {
        document.getElementById('toggleSidebar').addEventListener('click', () => {
            // Toggle sidebar visibility with CSS transition
            this.sidebar.classList.toggle('collapsed');
            
            // Refresh map dimensions after sidebar animation completes
            // This prevents gray areas or tiling issues in Leaflet
            setTimeout(() => {
                this.mapManager.map.invalidateSize();
            }, 400); 
        });

        // Layer Search / Filtering logic
        document.getElementById('layerSearch').addEventListener('input', (e) => {
            const term = e.target.value.toLowerCase();
            document.querySelectorAll('.layer-item').forEach(item => {
                const text = item.innerText.toLowerCase();
                // Show/Hide items based on search term matching
                item.style.display = text.includes(term) ? "block" : "none";
            });
        });
    }
}