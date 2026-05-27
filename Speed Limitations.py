import pandas as pd
from plyer import notification
import plotly.express as px

# Step 1: Load Traffic Data
data = {
    "road_name": ["Charminar Road", "Hitech City Main", "Banjara Hills Road", "Gachibowli Circle"],
    "latitude": [17.3850, 17.4500, 17.4000, 17.3850],
    "longitude": [78.4867, 78.3800, 78.4700, 78.5200],
    "congestion_level": [2, 6, 8, 9],  # Lower is better
}
df = pd.DataFrame(data)

# Step 2: Define Speed Limit Rules Based on Congestion Level
def calculate_speed_limit(congestion_level):
    if congestion_level <= 3:
        return "80 km/h"
    elif 3 < congestion_level <= 6:
        return "60 km/h"
    elif 6 < congestion_level <= 8:
        return "40 km/h"
    else:
        return "20 km/h"

# Apply the rules to the dataset
df['speed_limit'] = df['congestion_level'].apply(calculate_speed_limit)

# Step 3: Notify Users About Speed Limits
for _, row in df.iterrows():
    notification.notify(
        title="Speed Limit Update",
        message=f"Road: {row['road_name']}\nSpeed Limit: {row['speed_limit']}",
        app_name="Traffic Management System",
        timeout=5  # Notification timeout in seconds
    )

# Step 4: Visualize Roads with Speed Limits on a Map
fig = px.scatter_mapbox(
    df,
    lat="latitude",
    lon="longitude",
    hover_name="road_name",
    hover_data={"speed_limit": True, "congestion_level": True},
    color="speed_limit",
    size="congestion_level",
    color_discrete_map={
        "80 km/h": "green",
        "60 km/h": "blue",
        "40 km/h": "orange",
        "20 km/h": "red"
    },
    zoom=12,
    title="Hyderabad Roads: Speed Limits Based on Traffic"
)

# Configure map style
fig.update_layout(
    mapbox_style="open-street-map",
    margin={"r": 0, "t": 0, "l": 0, "b": 0},
)

# Show map in the browser
fig.show()
