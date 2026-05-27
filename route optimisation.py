import networkx as nx
import plotly.express as px
import pandas as pd

# Step 1: Define Hyderabad Road Network Data
data = {
    "start": ["Charminar", "Hitech City", "Charminar", "Banjara Hills", "Hitech City", "Gachibowli"],
    "end": ["Hitech City", "Banjara Hills", "Banjara Hills", "Gachibowli", "Gachibowli", "Madhapur"],
    "distance": [15, 10, 8, 12, 7, 5],  # Distance in km
    "traffic_density": [0.6, 0.4, 0.7, 0.5, 0.3, 0.2],  # Traffic density (0-1)
    "start_lat": [17.3616, 17.4500, 17.3616, 17.4165, 17.4500, 17.4401],
    "start_lon": [78.4747, 78.3800, 78.4747, 78.4286, 78.3800, 78.4133],
    "end_lat": [17.4500, 17.4165, 17.4165, 17.4401, 17.4401, 17.4411],
    "end_lon": [78.3800, 78.4286, 78.4286, 78.4133, 78.4133, 78.3915],
}

df = pd.DataFrame(data)

# Step 2: Rule-Based Weight Calculation
def calculate_weight(distance, traffic_density):
    """
    Adjust edge weights based on distance and traffic density.
    """
    return distance * (1 + traffic_density)

# Add weight column
df['weight'] = df.apply(lambda row: calculate_weight(row['distance'], row['traffic_density']), axis=1)

# Step 3: Create a Graph
G = nx.Graph()
for _, row in df.iterrows():
    G.add_edge(
        row['start'], row['end'],
        weight=row['weight'],
        distance=row['distance'],
        traffic_density=row['traffic_density'],
        start_lat=row['start_lat'], start_lon=row['start_lon'],
        end_lat=row['end_lat'], end_lon=row['end_lon']
    )

# Step 4: Route Optimization
def find_shortest_route(start, end):
    path = nx.shortest_path(G, source=start, target=end, weight='weight')
    total_weight = nx.shortest_path_length(G, source=start, target=end, weight='weight')
    return path, total_weight

# Example: User Input
start_location = "Charminar"
end_location = "Madhapur"
optimized_route, route_weight = find_shortest_route(start_location, end_location)

# Display Route Details
print(f"Optimized Route: {' -> '.join(optimized_route)}")
print(f"Estimated Travel Cost (weighted): {route_weight:.2f}")

# Step 5: Prepare Data for Visualization
route_edges = []
for i in range(len(optimized_route) - 1):
    for _, row in df.iterrows():
        if (row['start'] == optimized_route[i] and row['end'] == optimized_route[i + 1]) or \
           (row['end'] == optimized_route[i] and row['start'] == optimized_route[i + 1]):
            route_edges.append(row)

route_df = pd.DataFrame(route_edges)

# Step 6: Visualize the Optimized Route
fig = px.line_mapbox(
    route_df,
    lat=["start_lat", "end_lat"],
    lon=["start_lon", "end_lon"],
    hover_name="start",
    hover_data=["distance", "traffic_density"],
    title="Optimized Route in Hyderabad",
    labels={"weight": "Route Cost"},
)

fig.update_layout(
    mapbox_style="open-street-map",
    margin={"r": 0, "t": 0, "l": 0, "b": 0},
)

fig.show()
