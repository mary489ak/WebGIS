// Wait for the full DOM content to load before initializing the application
document.addEventListener('DOMContentLoaded', () => {
    const mapEngine = new MapManager('map');
    const ui = new UIManager(mapEngine);

    // Layer Checkbox Management
    document.querySelectorAll('.layer-chkbx').forEach(checkbox => {
        checkbox.addEventListener('change', function() {
            const layerId = this.value;
            // Create a safe ID string for DOM elements (e.g., replacing ':' with '-')
            const safeId = layerId.replace(':', '-');
            const legendDiv = document.getElementById('legend-' + safeId);

            if (this.checked) {
                // Add the WMS layer to the map
                mapEngine.addWMSLayer(layerId);
                
                // Fetch and display the Legend Graphic from GeoServer
                const legendUrl = `${mapEngine.baseUrl}?REQUEST=GetLegendGraphic&FORMAT=image/png&LAYER=${layerId}`;
                legendDiv.innerHTML = `<img src="${legendUrl}" class="legend-img">`;
            } else {
                // Remove the layer and clear the legend from the UI
                mapEngine.removeWMSLayer(layerId);
                legendDiv.innerHTML = '';
            }
        });
    });
});