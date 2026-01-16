import os
import cv2
import json

from image_processing import preprocess_image
from shape_detection import detect_shapes
from ocr_extraction import extract_text
from graph_builder import build_graph
from normalizer import normalize_graph, get_flow_signature
from comparator import compare_graphs


# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ORIGINAL_IMAGE = os.path.join(
    BASE_DIR, "data", "original", "flowchart1.jpeg"
)

REGENERATED_IMAGE = os.path.join(
    BASE_DIR, "data", "regenerated", "flowchart2.jpeg"
)

print("=" * 70)
print("FLOWCHART FUNCTIONAL COMPARISON SYSTEM")
print("=" * 70)
print(f"\nOriginal Image:    {ORIGINAL_IMAGE}")
print(f"Regenerated Image: {REGENERATED_IMAGE}\n")


def process_flowchart(image_path, name="Flowchart"):
    """
    Process a flowchart image and extract its functional structure.
    """
    print(f"\n[Processing {name}]")
    print("-" * 50)
    
    try:
        # Step 1: Preprocess image
        print("Step 1: Preprocessing image...")
        thresh = preprocess_image(image_path)
        
        # Step 2: Detect shapes
        print("Step 2: Detecting shapes...")
        shapes = detect_shapes(thresh)
        print(f"  -> Detected {len(shapes)} shapes")
        
        # Step 3: Extract text/labels
        print("Step 3: Extracting text from shapes...")
        image = cv2.imread(image_path)
        nodes = extract_text(image, shapes)
        print(f"  -> Extracted {len(nodes)} nodes")
        
        # Step 4: Build graph
        print("Step 4: Building flowchart graph...")
        graph = build_graph(nodes)
        print(f"  -> Graph has {len(graph.nodes)} nodes and {len(graph.edges)} edges")
        
        # Step 5: Normalize
        print("Step 5: Normalizing graph...")
        normalized_graph = normalize_graph(graph)
        
        # Get flow signature
        signature = get_flow_signature(normalized_graph)
        print(f"  -> Type distribution: {signature['type_distribution']}")
        print(f"  -> Branch points: {signature['branch_points']}")
        print(f"  -> Merge points: {signature['merge_points']}")
        
        return normalized_graph, nodes, signature
        
    except Exception as e:
        print(f"ERROR: Failed to process {name}")
        print(f"Details: {str(e)}")
        raise


# Process both flowcharts
try:
    G1, nodes1, sig1 = process_flowchart(ORIGINAL_IMAGE, "ORIGINAL Flowchart")
    G2, nodes2, sig2 = process_flowchart(REGENERATED_IMAGE, "REGENERATED Flowchart")
    
    # Perform functional comparison
    print("\n" + "=" * 70)
    print("FUNCTIONAL COMPARISON RESULTS")
    print("=" * 70)
    
    is_equivalent, message, details = compare_graphs(G1, G2, nodes1, nodes2)
    
    print(f"\nComparison Result: {'PASS' if is_equivalent else 'FAIL'}")
    print("-" * 70)
    print(message)
    print("-" * 70)
    
    # Print detailed analysis
    print("\nDetailed Analysis:")
    print(f"  Node Comparison:  {details['node_comparison']}")
    print(f"  Type Consistency: {details['type_consistency']}")
    print(f"  Edge Comparison:  {details['edge_comparison']}")
    print(f"  Flow Logic:       {details['flow_comparison']}")
    
    # Save results to file
    results = {
        "equivalent": is_equivalent,
        "message": message,
        "details": details,
        "original_signature": sig1,
        "regenerated_signature": sig2
    }
    
    output_file = os.path.join(BASE_DIR, "outputs", "comparison_result.json")
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\nResults saved to: {output_file}")
    print("=" * 70)
    
except Exception as e:
    print(f"\nFATAL ERROR: {str(e)}")
    import traceback
    traceback.print_exc()
