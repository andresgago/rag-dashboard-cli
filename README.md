# rag-dashboard-cli

## Overview
Compares retrieval strategies (`filtered`, `simplified`, `backoff`) over a toy catalog.  
Provides relative cost estimates and items context.

## Usage
```bash
cd rag-dashboard-cli
python -m rag_dashboard_cli "Nike black size 42" --mode filtered --topk 5
python -m rag_dashboard_cli "Adidas white size 42" --mode simplified
python -m rag_dashboard_cli "Nike black size 42" --compare --context --show-cost
```

## Examples

### Filtered mode
```bash
python -m rag_dashboard_cli "Nike black size 42" --mode filtered --topk 5
```
```text
## Mode: filtered
- sku-001 | nike | Nike Air Zoom Pegasus | black | size 42
```

### Simplified mode
```bash
python -m rag_dashboard_cli "Adidas white size 42" --mode simplified
```
```text
## Mode: simplified
- sku-002 | adidas | Adidas Ultraboost | white | size 42
```

### Compare all modes with context and cost
```bash
python -m rag_dashboard_cli "Nike black size 42" --compare --context --show-cost
```
```text
## Mode: filtered
- sku-001 | nike | Nike Air Zoom Pegasus | black | size 42
- Nike Air Zoom Pegasus (brand: nike, color: black, size: 42, id: sku-001)
Relative cost: 1.0

## Mode: simplified
- sku-001 | nike | Nike Air Zoom Pegasus | black | size 42
- Nike Air Zoom Pegasus (brand: nike, color: black, size: 42, id: sku-001)
Relative cost: 0.6

## Mode: backoff
- sku-001 | nike | Nike Air Zoom Pegasus | black | size 42
- Nike Air Zoom Pegasus (brand: nike, color: black, size: 42, id: sku-001)
Relative cost: 0.8
```

---

### Edge case (no brand/color)
```bash
python -m rag_dashboard_cli "random text" --compare --show-cost
```
```text
## Mode: filtered
- sku-001 | nike | Nike Air Zoom Pegasus | black | size 42
- sku-002 | adidas | Adidas Ultraboost | white | size 42
Relative cost: 1.0

## Mode: simplified
- sku-001 | nike | Nike Air Zoom Pegasus | black | size 42
- sku-002 | adidas | Adidas Ultraboost | white | size 42
Relative cost: 0.6

## Mode: backoff
- sku-001 | nike | Nike Air Zoom Pegasus | black | size 42
- sku-002 | adidas | Adidas Ultraboost | white | size 42
Relative cost: 0.8
```
