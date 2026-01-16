# Flowchart Functional Comparison System

## Overview
This system performs **functional comparison** of two flowcharts:
1. **Original flowchart** (from image)
2. **Regenerated flowchart** (from JSON conversion and regeneration)

The comparison determines if both flowcharts are **functionally equivalent**, meaning they perform the same logical operations and follow the same flow paths.

---

## How It Works

### Step 1: Image Processing
- **Input**: Flowchart JPEG image
- **Process**: 
  - Convert to grayscale
  - Apply Gaussian blur for smoothing
  - Apply adaptive thresholding to extract shapes
- **Output**: Binary image with clear shape boundaries

### Step 2: Shape Detection
- **Input**: Processed binary image
- **Process**:
  - Find contours using OpenCV
  - Filter noise (shapes smaller than 300 pixels)
  - Classify shapes by vertex count:
    - **4 vertices** → Process box
    - **3 vertices** → Decision diamond
    - **5+ vertices** → Terminal (Start/End)
  - Extract position and spatial information
- **Output**: List of detected shapes with properties

### Step 3: Text Extraction
- **Input**: Original image + detected shapes
- **Process**:
  - Extract Region of Interest (ROI) for each shape
  - Use Tesseract OCR (if available) to extract text
  - Fallback to shape-based labels if OCR fails
  - Preserve shape coordinates and type information
- **Output**: Nodes with text labels and positions

### Step 4: Graph Building
- **Input**: Extracted nodes
- **Process**:
  - Create directed graph (DiGraph)
  - Add nodes with properties (type, text, position)
  - Establish edges based on spatial flow:
    - Sort nodes top-to-bottom
    - Connect sequential nodes
    - Consider geometric proximity
  - Respect flowchart direction (top → bottom)
- **Output**: NetworkX directed graph

### Step 5: Graph Normalization
- **Input**: Raw flowchart graph
- **Process**:
  - Standardize node types:
    - Terminal: Start/End points
    - Process: Action/operation boxes
    - Decision: Conditional branches
    - IO: Input/Output operations
  - Normalize text labels:
    - Lowercase conversion
    - Remove whitespace
    - Apply substitution rules (e.g., `x=x+1` → `increment(x)`)
  - Create flow signature for structural analysis
- **Output**: Normalized graph ready for comparison

### Step 6: Functional Comparison
- **Input**: Two normalized graphs
- **Comparison Criteria**:

  1. **Node Structure**
     - Count total nodes
     - Verify node counts match
  
  2. **Type Distribution**
     - Count each node type (Process, Decision, Terminal, IO)
     - Ensure both flowcharts have same type distribution
  
  3. **Edge/Connection Analysis**
     - Compare graph edges
     - Identify missing or extra connections
     - Check flow continuity
  
  4. **Logical Flow Analysis**
     - Count branch points (out_degree > 1)
     - Count merge points (in_degree > 1)
     - Verify decision logic is preserved
     - Check for circular dependencies

- **Output**: 
  - **PASS**: Flowcharts are functionally equivalent
  - **FAIL**: Detailed report of functional differences

---

## Functional Comparison Output

### Result Example - PASS ✓
```
Comparison Result: PASS
-----------------------------------------------
Both flowcharts are FUNCTIONALLY EQUIVALENT

Detailed Analysis:
  Node Comparison:  Both have 9 nodes - Structural match
  Type Consistency: Type distribution matches: Process(3), Terminal(6)
  Edge Comparison:  Both have 8 edges with identical connections
  Flow Logic:       Flow logic consistent: 0 branches, 0 merges
```

### Result Example - FAIL ✗
```
Comparison Result: FAIL
-----------------------------------------------
Flowcharts are NOT functionally equivalent:
- Structural difference: G1 has 9 nodes, G2 has 7 nodes (difference: 2)
- Type mismatch: Decision: 0 vs 1, Process: 3 vs 5, Terminal: 6 vs 1
- Flow difference: Edge mismatch: Missing in G2: 6 edges, Extra in G2: 4 edges
- Logical difference: Flow logic mismatch: Branch points: 0 vs 1

Detailed Analysis:
  Node Comparison:  G1 has 9 nodes, G2 has 7 nodes (difference: 2)
  Type Consistency: Type mismatch: Decision: 0 vs 1, Process: 3 vs 5, Terminal: 6 vs 1
  Edge Comparison:  Edge mismatch: Missing in G2: 6 edges, Extra in G2: 4 edges
  Flow Logic:       Flow logic mismatch: Branch points: 0 vs 1
```

---

## Key Metrics

### Node Comparison
- **Structural Match**: Verifies both flowcharts have the same number of nodes
- **Difference**: Absolute difference in node count

### Type Consistency
- **Type Distribution**: Breakdown of node types in each flowchart
- **Mismatch Report**: Which types differ and by how much

### Edge Comparison
- **Connection Count**: Total edges in each graph
- **Missing Edges**: Connections in G1 but not in G2
- **Extra Edges**: Connections in G2 but not in G1

### Flow Logic
- **Branch Points**: Nodes with multiple outgoing paths (Decision nodes)
- **Merge Points**: Nodes with multiple incoming paths
- **Flow Consistency**: Whether decision structures match

---

## Interpretation Guide

### PASS Cases ✓
- Same node count
- Same type distribution
- Identical edges/connections
- Same branching structure
- **Meaning**: Flowcharts perform identical operations in identical order

### FAIL Cases ✗

#### Structural Difference
- **Problem**: Different number of nodes
- **Likely Cause**: 
  - Missing shapes in regeneration
  - Extra shapes added
  - Shape detection issue
- **Action**: Verify all flowchart elements were captured

#### Type Mismatch
- **Problem**: Different distribution of Process/Decision/Terminal nodes
- **Likely Cause**:
  - Wrong shape classification in regeneration
  - Missing decision logic
  - Process boxes converted to different type
- **Action**: Check shape types in regenerated flowchart

#### Edge/Connection Mismatch
- **Problem**: Different flow connections
- **Likely Cause**:
  - Wrong sequence of operations
  - Missing or broken connections
  - Changed flow logic
- **Action**: Review flow direction and node sequence

#### Flow Logic Mismatch
- **Problem**: Different branching structure
- **Likely Cause**:
  - Decision nodes removed or added
  - Branch conditions changed
  - Merge points altered
- **Action**: Verify decision points and branches match

---

## Output Files

### Main Report
- **Location**: `outputs/comparison_result.json`
- **Format**: JSON
- **Contents**:
  - Equivalence status (true/false)
  - Detailed message
  - Individual comparison results
  - Original flowchart signature
  - Regenerated flowchart signature

### Signatures
Both flowcharts generate a functional signature containing:
- Node count
- Edge count
- Type distribution (breakdown by type)
- Branch points count
- Merge points count

---

## Running the Comparison

```bash
cd src
python main.py
```

**Output**:
1. Detailed step-by-step processing log
2. Comparison results displayed in terminal
3. JSON report saved to `outputs/comparison_result.json`

---

## Configuration

### Shape Detection Parameters
- **Min Area Threshold**: 300 pixels
  - Filters out noise smaller than this
  - Adjust in `shape_detection.py` if needed

### Text Normalization Rules
- Located in `normalizer.py`
- Add custom substitution rules as needed
- Examples: `x=x+1 → increment(x)`

### OCR Configuration
- Uses Tesseract OCR if available
- Graceful fallback to shape-based labels
- PSM mode: 6 (uniform text)

---

## Limitations

1. **OCR Accuracy**: Text extraction depends on image quality
   - Clear, well-formatted flowcharts work best
   - Handwritten text may not be recognized

2. **Shape Detection**: Requires distinct, clear shapes
   - Overlapping shapes may be merged
   - Very small shapes are filtered out
   - Unusual shapes may be misclassified

3. **Connection Inference**: Edges created based on spatial proximity
   - May not capture explicit connecting lines
   - Assumes top-to-bottom flow
   - Multiple horizontal branches may have issues

4. **Functional vs. Visual**: Compares logical structure only
   - Doesn't check exact text content (normalized instead)
   - Doesn't compare visual styling
   - Doesn't verify specific variable names

---

## Requirements

- Python 3.7+
- opencv-python
- networkx
- pytesseract (optional, for OCR)
- Tesseract-OCR (optional, for text extraction)

---

## Troubleshooting

### Issue: "Too many shapes detected"
- **Cause**: Noise in image
- **Solution**: Increase min_area_threshold in shape_detection.py

### Issue: "No shapes detected"
- **Cause**: Preprocessing not working
- **Solution**: Check image quality and contrast

### Issue: "Wrong node connections"
- **Cause**: Spatial relationship algorithm
- **Solution**: Check node positions and adjust connection threshold

### Issue: "OCR not extracting text"
- **Cause**: Tesseract not installed
- **Solution**: Install Tesseract or accept shape-based labels

---

## Future Enhancements

1. **Visual Connector Detection**: Recognize explicit connecting lines
2. **Label-based Matching**: Compare specific operation labels
3. **Conditional Path Analysis**: Verify decision logic in detail
4. **Performance Metrics**: Calculate similarity percentage
5. **Detailed Diff Report**: Show exact differences between flowcharts
6. **Interactive Visualization**: Display comparison with highlights

---

**System Status**: Operational ✓
**Last Updated**: January 16, 2026
**Version**: 1.0
