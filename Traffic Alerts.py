import pandas as pd
from plyer import notification
import plotly.express as px

# Step 1: Load Traffic Data
data = {
    "place_name": ["Charminar", "Hitech City", "Banjara Hills", "Gachibowli"],
    "latitude": [17.3850, 17.4500, 17.4000, 17.3850],
    "longitude": [78.4867, 78.3800, 78.4700, 78.5200],
    "timestamp": ["2023-12-20 08:00:00", "2023-12-20 09:00:00", "2023-12-20 10:00:00", "2023-12-20 11:00:00"],
    "congestion_level": [8, 6, 9, 10],  # Higher number indicates more congestion
}
df = pd.DataFrame(data)

# Step 2: Preprocess Data
df['timestamp'] = pd.to_datetime(df['timestamp'])
grouped_data = df.groupby(['place_name', 'latitude', 'longitude']).agg({'congestion_level': 'mean'}).reset_index()

# Step 3: Generate Traffic Alerts
threshold = 7  # Congestion threshold for alerts
alerts = []
for _, row in grouped_data.iterrows():
    if row['congestion_level'] > threshold:
        alerts.append(f"Heavy traffic at {row['place_name']} ({row['latitude']}, {row['longitude']}) with congestion level {row['congestion_level']}.")

# Step 4: Send Notifications
if alerts:
    for alert in alerts:
        notification.notify(
            title="Traffic Alert",
            message=alert,
            app_name="Traffic Management System",
            timeout=5  # Notification timeout in seconds
        )
else:
    notification.notify(
        title="Traffic Update",
        message="No significant traffic congestion detected.",
        app_name="Traffic Management System",
        timeout=5
    )

# Step 5: Create Interactive Map with Traffic Hotspots
fig = px.scatter_mapbox(
    grouped_data,
    lat="latitude",
    lon="longitude",
    size="congestion_level",
    color="congestion_level",
    hover_name="place_name",
    color_continuous_scale=px.colors.cyclical.IceFire,
    size_max=15,
    zoom=12,
    title="Traffic Hotspots in Hyderabad"
)

# Configure map style
fig.update_layout(
    mapbox_style="open-street-map",
    margin={"r": 0, "t": 0, "l": 0, "b": 0},
)

# Display the map in a browser
fig.show()
