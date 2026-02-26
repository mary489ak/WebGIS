import os
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv
from gis_manager import GISManager

# 1. Load environment variables from .env file
# This command ensures credentials are read from the hidden .env file for security
load_dotenv()

app = Flask(__name__)

# 2. Framework Security Configuration
# Secret key used for session security and data encryption
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

# 3. Retrieve connection credentials from environment variables
# The keys in os.getenv must exactly match the keys defined in your .env file
USER = os.getenv('GEOSERVER_USER')
PASS = os.getenv('GEOSERVER_PASSWORD')

# Initialize the GIS Management class
# This object handles all transactions and communications with GeoServer
gis_gateway = GISManager(USER, PASS)

@app.route('/')
def index():
    """Main route that sends the layer list to the frontend (Glassmorphism sidebar)"""
    try:
        # Call method to retrieve a list of cleaned and formatted layer names
        layers_list = gis_gateway.get_cleaned_layers()
        
        # Pass the list to index.html for rendering via a Jinja2 for-loop
        return render_template('index.html', layers=layers_list)
    except Exception as e:
        # Display error message if connection to GeoServer fails
        return f"Error connecting to GeoServer: {str(e)}", 500

@app.route('/api/layer-info/<layer_id>')
def layer_info(layer_id):
    """API endpoint to fetch descriptive details of a specific layer (for future use)"""
    # Note: Ensure get_layer_details is implemented in your gis_manager class
    try:
        info = gis_gateway.get_layer_details(layer_id)
        return jsonify(info)
    except:
        return jsonify({"error": "Layer details not found"}), 404

if __name__ == '__main__':
    # Run the local development server on port 5000
    # debug=True enables hot-reloading for real-time code changes
    app.run(debug=True, port=5000)