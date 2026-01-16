import networkx as nx

def build_graph(nodes):
    """
    Build a directed graph representing the flowchart logic.
    
    Nodes are added with their properties (type, text, position).
    Edges are created based on spatial proximity and flow direction (top to bottom).
    """
    G = nx.DiGraph()

    # Add all nodes with their properties
    for node in nodes:
        G.add_node(
            node["id"],
            type=node["type"],
            text=node["text"]
        )

    # Create edges based on spatial flow (top to bottom, left to right)
    # Nodes are connected if they are roughly aligned vertically
    if len(nodes) > 1:
        # Sort nodes by Y position (top to bottom)
        sorted_nodes = sorted(nodes, key=lambda n: n.get("center", (0, 0))[1])
        
        for i in range(len(sorted_nodes) - 1):
            current = sorted_nodes[i]
            next_node = sorted_nodes[i + 1]
            
            # Connect sequential nodes
            G.add_edge(current["id"], next_node["id"])
    
    return G


def build_graph_from_coordinates(nodes):
    """
    Alternative graph building that uses spatial relationships.
    Connects nodes based on geometric proximity.
    """
    G = nx.DiGraph()

    # Add all nodes
    for node in nodes:
        G.add_node(
            node["id"],
            type=node["type"],
            text=node["text"],
            position=node.get("center", (0, 0))
        )

    # Connect nodes based on spatial relationships
    threshold_distance = 150  # pixels
    
    for i, node_i in enumerate(nodes):
        x1, y1 = node_i.get("center", (0, 0))
        
        # Find nearest node below this one
        candidates = []
        for j, node_j in enumerate(nodes):
            if i == j:
                continue
            x2, y2 = node_j.get("center", (0, 0))
            
            # Must be below (y2 > y1)
            if y2 > y1:
                # Calculate distance
                dx = abs(x2 - x1)
                dy = y2 - y1
                
                # Allow some horizontal offset
                if dx < 100 and dy < threshold_distance:
                    distance = (dx ** 2 + dy ** 2) ** 0.5
                    candidates.append((j, distance))
        
        # Connect to nearest candidate
        if candidates:
            nearest = min(candidates, key=lambda x: x[1])
            nearest_idx = nearest[0]
            G.add_edge(node_i["id"], nodes[nearest_idx]["id"])
    
    return G

