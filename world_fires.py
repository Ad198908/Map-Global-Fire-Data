"""
Project name: World Fires Analysis
Author: Adhanet Gebretensay
Purpose: To analyze global fire data and identify patterns and trends
starter code:
Date:12/1/2026
"""

import csv
import plotly.express as ex
from plotly.graph_objs import Scattergeo, Layout
from plotly import offline

def map_world_fires(fire_data = "world_fires.csv", output_data =  "world_fires.html", max_entries = 1000):

    """this function reads 1000 data entries from a CSV file and creates an interactive map of world fires.
    """

    lon = []
    lat = []
    brightness = []
    hover_texts =  []
    with open(fire_data, mode = "r", encoding = "utf-8", newline ="")as file:
        reader = csv.reader(file)
        header = next(reader)
        lon_index = 1
        lat_index = 0
        birghtness_index = 2
        date_index = 5
    for index, col_name in enumerate(header):
        name = col_name.strip().lower()
        if name == "longitude":
            lon_index = index
        elif name == "latitude":
            lat_index = index
        elif name == "brightness":
            brightness_index = index
        elif name == "acq_date":
             date_index = index
        
    


    
