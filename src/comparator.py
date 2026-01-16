"""
Advanced functional comparator for flowcharts.
Compares flowcharts based on:
1. Node/shape types and sequence
2. Logical flow and branches
3. Connection patterns
4. Decision paths
"""

def compare_graphs(G1, G2, shapes1=None, shapes2=None):
    """
    Functionally compare two flowchart graphs.
    
    Args:
        G1: First flowchart graph
        G2: Second flowchart graph
        shapes1: Shape list from first image (optional)
        shapes2: Shape list from second image (optional)
    
    Returns:
        Tuple of (is_equivalent: bool, message: str, details: dict)
    """
    
    issues = []
    details = {
        "node_comparison": None,
        "edge_comparison": None,
        "flow_comparison": None,
        "type_consistency": None
    }
    
    # 1. Compare node counts (basic structural check)
    node_count_match, node_msg = compare_node_structure(G1, G2)
    details["node_comparison"] = node_msg
    if not node_count_match:
        issues.append(f"Structural difference: {node_msg}")
    
    # 2. Compare node types sequence
    type_match, type_msg = compare_node_types(G1, G2)
    details["type_consistency"] = type_msg
    if not type_match:
        issues.append(f"Type mismatch: {type_msg}")
    
    # 3. Compare edges/connections
    edge_match, edge_msg = compare_edges(G1, G2)
    details["edge_comparison"] = edge_msg
    if not edge_match:
        issues.append(f"Flow difference: {edge_msg}")
    
    # 4. Analyze flow logic
    flow_match, flow_msg = compare_flow_logic(G1, G2)
    details["flow_comparison"] = flow_msg
    if not flow_match:
        issues.append(f"Logical difference: {flow_msg}")
    
    # Determine overall equivalence
    if not issues:
        return True, "Both flowcharts are FUNCTIONALLY EQUIVALENT", details
    else:
        error_report = "\n".join(issues)
        return False, f"Flowcharts are NOT functionally equivalent:\n{error_report}", details


def compare_node_structure(G1, G2):
    """Compare the structural properties of nodes."""
    nodes1 = len(G1.nodes)
    nodes2 = len(G2.nodes)
    
    if nodes1 == nodes2:
        return True, f"Both have {nodes1} nodes - Structural match"
    else:
        difference = abs(nodes1 - nodes2)
        return False, f"G1 has {nodes1} nodes, G2 has {nodes2} nodes (difference: {difference})"


def compare_node_types(G1, G2):
    """Compare the sequence and type of nodes."""
    nodes1 = list(G1.nodes)
    nodes2 = list(G2.nodes)
    
    # Get type sequences
    types1 = [G1.nodes[n].get("type", "Unknown") for n in nodes1]
    types2 = [G2.nodes[n].get("type", "Unknown") for n in nodes2]
    
    # Count each type
    from collections import Counter
    type_count1 = Counter(types1)
    type_count2 = Counter(types2)
    
    if type_count1 == type_count2:
        type_list = ", ".join([f"{t}({c})" for t, c in type_count1.items()])
        return True, f"Type distribution matches: {type_list}"
    else:
        mismatches = []
        all_types = set(type_count1.keys()) | set(type_count2.keys())
        for t in all_types:
            c1 = type_count1.get(t, 0)
            c2 = type_count2.get(t, 0)
            if c1 != c2:
                mismatches.append(f"{t}: {c1} vs {c2}")
        return False, f"Type mismatch: {', '.join(mismatches)}"


def compare_edges(G1, G2):
    """Compare the edge structure and connections."""
    edges1 = set(G1.edges)
    edges2 = set(G2.edges)
    
    if edges1 == edges2:
        return True, f"Both have {len(edges1)} edges with identical connections"
    else:
        missing_in_g2 = edges1 - edges2
        missing_in_g1 = edges2 - edges1
        
        msg_parts = []
        if missing_in_g2:
            msg_parts.append(f"Missing in G2: {len(missing_in_g2)} edges")
        if missing_in_g1:
            msg_parts.append(f"Extra in G2: {len(missing_in_g1)} edges")
        
        return False, f"Edge mismatch: {', '.join(msg_parts)}"


def compare_flow_logic(G1, G2):
    """Compare the logical flow and branch structure."""
    
    # Analyze decision points and branches
    decisions1 = analyze_decision_paths(G1)
    decisions2 = analyze_decision_paths(G2)
    
    # Check if branching structure is similar
    branches1 = sum(1 for node in G1.nodes if G1.out_degree(node) > 1)
    branches2 = sum(1 for node in G2.nodes if G2.out_degree(node) > 1)
    
    # Check if merge/join points are similar
    merges1 = sum(1 for node in G1.nodes if G1.in_degree(node) > 1)
    merges2 = sum(1 for node in G2.nodes if G2.in_degree(node) > 1)
    
    issues = []
    
    if branches1 != branches2:
        issues.append(f"Branch points: {branches1} vs {branches2}")
    
    if merges1 != merges2:
        issues.append(f"Merge points: {merges1} vs {merges2}")
    
    if not issues:
        return True, f"Flow logic consistent: {branches1} branches, {merges1} merges"
    else:
        return False, f"Flow logic mismatch: {', '.join(issues)}"


def analyze_decision_paths(G):
    """Analyze the decision nodes and their paths."""
    decision_nodes = []
    for node in G.nodes:
        node_type = G.nodes[node].get("type", "Unknown")
        if node_type == "Decision":
            out_degree = G.out_degree(node)
            decision_nodes.append({
                "node": node,
                "branches": out_degree
            })
    return decision_nodes
