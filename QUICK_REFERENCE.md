# Quick Reference - Flowchart Functional Comparison

## What This System Does

Compares two flowchart images to determine if they are **functionally equivalent**:
- ✓ Same logical operations?
- ✓ Same sequence of steps?
- ✓ Same decision logic?
- ✓ Same flow connections?

**Result**: PASS (Functionally Equivalent) or FAIL (Functional Differences)

---

## Running the System

```bash
cd flowchart_func_comparisor/src
python main.py
```

**Output**:
- Console report with detailed analysis
- JSON file: `outputs/comparison_result.json`

---

## Understanding Results

### PASS ✓ Example
```
Both flowcharts are FUNCTIONALLY EQUIVALENT

Node Comparison:  Both have 9 nodes - Structural match
Type Consistency: Type distribution matches: Process(3), Terminal(6)
Edge Comparison:  Both have 8 edges with identical connections
Flow Logic:       Flow logic consistent: 0 branches, 0 merges
```

**Meaning**: Both flowcharts do the same thing in the same order.

---

### FAIL ✗ Example
```
Flowcharts are NOT functionally equivalent:

Structural difference: G1 has 9 nodes, G2 has 7 nodes (difference: 2)
Type mismatch: Decision: 0 vs 1, Process: 3 vs 5, Terminal: 6 vs 1
Flow difference: Edge mismatch: Missing in G2: 6 edges, Extra in G2: 4 edges
```

**Meaning**: Flowcharts have different structure or logic.

---

## What Each Check Means

| Check | Passing | Failing |
|-------|---------|---------|
| **Node Comparison** | Same node count | Different number of shapes/steps |
| **Type Consistency** | Same Process/Decision/Terminal distribution | Different operation types |
| **Edge Comparison** | Same connections between nodes | Different flow/sequence |
| **Flow Logic** | Same branch/merge structure | Different decision logic |

---

## Common Issues & Solutions

### "G1 has 9 nodes, G2 has 7 nodes"
- **Problem**: Regenerated flowchart is missing 2 elements
- **Action**: Check if shapes were lost in JSON conversion

### "Type mismatch: Decision: 0 vs 1"
- **Problem**: Original has no decision diamond, but regenerated does
- **Action**: Verify decision logic wasn't added incorrectly

### "Edge mismatch: Missing in G2: 6 edges"
- **Problem**: Regenerated flowchart has broken connections
- **Action**: Check flow direction and shape sequence

### "Flow logic mismatch: Branch points: 0 vs 1"
- **Problem**: Different branching structure
- **Action**: Verify conditional logic matches

---

## File Structure

```
flowchart_func_comparisor/
├── data/
│   ├── original/
│   │   └── flowchart1.jpeg      (Original image)
│   └── regenerated/
│       └── flowchart2.jpeg      (Regenerated image)
├── outputs/
│   └── comparison_result.json   (Results)
├── src/
│   ├── main.py                  (Main program)
│   ├── image_processing.py      (Image preprocessing)
│   ├── shape_detection.py       (Shape detection)
│   ├── ocr_extraction.py        (Text extraction)
│   ├── graph_builder.py         (Graph creation)
│   ├── normalizer.py            (Graph normalization)
│   └── comparator.py            (Functional comparison)
├── FUNCTIONAL_COMPARISON_GUIDE.md
└── README.md
```

---

## Key Metrics Explained

### Node Count
- **Definition**: Total number of shapes/steps in flowchart
- **Ideal**: Should be identical for equivalent flowcharts

### Type Distribution
- **Process**: Operation/action boxes
- **Decision**: Diamond-shaped decision points
- **Terminal**: Start/End ovals or rounded rectangles
- **IO**: Input/Output data operations

### Edge Count
- **Definition**: Number of connections between shapes
- **Formula**: Typically (Number of Nodes - 1) for linear flow

### Branch Points
- **Definition**: Nodes with multiple outgoing paths
- **Location**: Decision nodes with YES/NO branches
- **Impact**: Should match for functional equivalence

### Merge Points
- **Definition**: Nodes with multiple incoming paths
- **Location**: Where parallel paths converge
- **Impact**: Should match for functional equivalence

---

## JSON Output Example

```json
{
  "equivalent": false,
  "message": "Flowcharts are NOT functionally equivalent...",
  "details": {
    "node_comparison": "G1 has 9 nodes, G2 has 7 nodes",
    "type_consistency": "Type mismatch: Decision: 0 vs 1...",
    "edge_comparison": "Edge mismatch: Missing in G2: 6 edges...",
    "flow_comparison": "Flow logic consistent: 0 branches, 0 merges"
  },
  "original_signature": {
    "node_count": 9,
    "edge_count": 8,
    "type_distribution": {"Process": 3, "Terminal": 6},
    "branch_points": 0,
    "merge_points": 0
  },
  "regenerated_signature": {
    "node_count": 7,
    "edge_count": 6,
    "type_distribution": {"Process": 5, "Terminal": 1, "Decision": 1},
    "branch_points": 0,
    "merge_points": 0
  }
}
```

---

## Interpretation Rules

### For PASS Result
1. Node counts must match
2. Type distributions must match
3. Edge connections must match
4. Branch/merge structures must match

**Conclusion**: Flowcharts are functionally identical

### For FAIL Result
Check in this order:
1. **Different node count?** → Missing or extra shapes
2. **Different types?** → Wrong shape classifications
3. **Different edges?** → Broken flow connections
4. **Different branches?** → Changed decision logic

---

## Tips for Best Results

1. **Clear Images**: Use high-contrast, well-lit flowchart images
2. **Standard Shapes**: Use standard flowchart symbols
3. **Clear Connections**: Ensure nodes are clearly connected
4. **Consistent Format**: Both images should use same style
5. **No Overlaps**: Avoid overlapping shapes
6. **Good Spacing**: Leave space between elements

---

## Technical Details

- **Graph Type**: Directed Acyclic Graph (DAG)
- **Shape Classes**: Process, Decision, Terminal, IO
- **Text Normalization**: Lowercase, whitespace removal, substitution rules
- **Spatial Analysis**: Top-to-bottom flow detection
- **Comparison Strategy**: Multi-level structural and logical analysis

---

## Support & Customization

### Adjust Shape Detection Sensitivity
**File**: `src/shape_detection.py`
```python
min_area = 300  # Adjust this value (pixels)
```

### Add Text Normalization Rules
**File**: `src/normalizer.py`
```python
rules = {
    "pattern": "replacement",
    "x=x+1": "increment(x)"
}
```

### Change Connection Threshold
**File**: `src/graph_builder.py`
```python
threshold_distance = 150  # Adjust this value (pixels)
```

---

## Version & Date
- **Version**: 1.0
- **Last Updated**: January 16, 2026
- **Status**: Production Ready ✓

---

**Questions?** Check `FUNCTIONAL_COMPARISON_GUIDE.md` for detailed documentation.
