"""
Normalize flowchart graphs for comparison.
Handles:
1. Text normalization (remove spaces, lowercase)
2. Node label unification
3. Flow pattern standardization
"""

def normalize_text(text):
    """Normalize text for comparison."""
    if not text:
        return ""
    
    text = text.lower().strip()
    text = text.replace(" ", "").replace("\n", "")
    
    # Common substitutions
    rules = {
        "x=x+1": "increment(x)",
        "x=x-1": "decrement(x)",
        "i++": "increment(i)",
        "i--": "decrement(i)",
        "start": "start",
        "end": "end",
        "input": "input",
        "output": "output",
        "process": "process",
        "decision": "decision"
    }
    
    # Apply substitution rules
    for pattern, replacement in rules.items():
        if pattern in text:
            text = text.replace(pattern, replacement)
    
    return text


def normalize_node_types(G):
    """
    Normalize node types to standard flowchart symbols:
    - Terminal (Start/End)
    - Process
    - Decision
    - Input/Output
    """
    for node in G.nodes:
        node_type = G.nodes[node].get("type", "Unknown")
        
        # Map to standard types
        if node_type in ["StartEnd", "Terminal", "Start", "End"]:
            G.nodes[node]["type"] = "Terminal"
        elif node_type in ["Process", "Action"]:
            G.nodes[node]["type"] = "Process"
        elif node_type in ["Decision", "Branch"]:
            G.nodes[node]["type"] = "Decision"
        elif node_type in ["Input", "Output", "Data"]:
            G.nodes[node]["type"] = "IO"
        else:
            G.nodes[node]["type"] = "Process"  # Default
    
    return G


def normalize_graph(G):
    """
    Normalize the entire graph for functional comparison.
    """
    # Normalize node types
    G = normalize_node_types(G)
    
    # Normalize node text labels
    for node in G.nodes:
        original_text = G.nodes[node].get("text", "")
        normalized = normalize_text(original_text)
        G.nodes[node]["text"] = normalized
    
    return G


def get_flow_signature(G):
    """
    Generate a signature of the flow pattern.
    Useful for comparing overall structure without text content.
    """
    signature = {
        "node_count": len(G.nodes),
        "edge_count": len(G.edges),
        "type_distribution": {},
        "branch_points": 0,
        "merge_points": 0,
        "max_path_length": 0
    }
    
    # Count node types
    from collections import Counter
    types = [G.nodes[n].get("type", "Unknown") for n in G.nodes]
    signature["type_distribution"] = dict(Counter(types))
    
    # Count branch and merge points
    for node in G.nodes:
        out_degree = G.out_degree(node)
        in_degree = G.in_degree(node)
        
        if out_degree > 1:
            signature["branch_points"] += 1
        if in_degree > 1:
            signature["merge_points"] += 1
    
    return signature

