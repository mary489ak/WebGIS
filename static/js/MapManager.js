class MapManager {
    constructor(mapId) {
        this.map = L.map(mapId).setView([32.42, 53.68], 5);
        this.activeLayers = {};
        this.baseUrl = "http://localhost:8080/geoserver/wms";
        this.initBaseMap();
    }

    initBaseMap() {
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(this.map);
        L.control.scale({ imperial: false }).addTo(this.map);
    }

    addWMSLayer(layerId) {
        this.activeLayers[layerId] = L.tileLayer.wms(this.baseUrl, {
            layers: layerId,
            format: 'image/png',
            transparent: true,
            version: '1.1.1'
        }).addTo(this.map);
    }

    removeWMSLayer(layerId) {
        if (this.activeLayers[layerId]) {
            this.map.removeLayer(this.activeLayers[layerId]);
            delete this.activeLayers[layerId];
        }
    }

    refreshSize() {
        setTimeout(() => this.map.invalidateSize(), 350);
    }
}