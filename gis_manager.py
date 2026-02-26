import requests

class GISManager:
    """
    Manages communication with GeoServer services (WMS/WFS/REST API)
    """
    def __init__(self, user, password):
        self.user = user
        self.password = password
        # Base GeoServer URL - Ideally moved to .env, but accessible here as default
        self.base_url = "http://localhost:8080/geoserver"

    def get_cleaned_layers(self, target_workspace=None):
        """
        Fetches layer list via REST API and cleans names for UI display
        """
        api_url = f"{self.base_url}/rest/layers.json"
        layers_list = []

        try:
            # Use Basic Authentication for REST API access
            response = requests.get(
                api_url, 
                auth=(self.user, self.password),
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            # Extract layers from GeoServer's JSON structure
            all_layers = data.get('layers', {}).get('layer', [])
            
            for layer in all_layers:
                full_name = layer['name'] # Format: workspace:layer_name
                
                # Filter by workspace (Optional)
                if target_workspace and not full_name.startswith(f"{target_workspace}:"):
                    continue
                
                # Clean name for display: remove prefix and replace underscores with spaces
                # Example: 'my_ws:fault_lines' -> 'Fault Lines'
                display_name = full_name.split(':')[-1].replace('_', ' ').title()
                
                layers_list.append({
                    'full_id': full_name,        # Complete ID for map layer calls
                    'display_name': display_name # Human-readable name for the sidebar
                })
            
            return layers_list

        except Exception as e:
            print(f"❌ GIS Manager Error: {e}")
            return []

    def get_wfs_url(self):
        """
        Returns the WFS endpoint URL for client-side spatial analysis
        """
        return f"{self.base_url}/wfs"