
import argparse

CATALOG = [
    {"id": "sku-001", "brand": "nike", "name": "Nike Air Zoom Pegasus", "color": "black", "size": 42},
    {"id": "sku-002", "brand": "adidas", "name": "Adidas Ultraboost", "color": "white", "size": 42},
]

RELATIVE_COST = {"filtered": 1.0, "simplified": 0.6, "backoff": 0.8}

def retrieve(query: str, mode: str = "filtered", topk: int = 5):
    if "nike" in query.lower():
        items = [it for it in CATALOG if it["brand"]=="nike"]
    elif "adidas" in query.lower():
        items = [it for it in CATALOG if it["brand"]=="adidas"]
    else:
        items = CATALOG
    return items[:topk]

def main():
    parser = argparse.ArgumentParser(description="RAG Dashboard CLI")
    parser.add_argument("query", type=str)
    parser.add_argument("--mode", choices=["filtered","simplified","backoff"], default="filtered")
    parser.add_argument("--topk", type=int, default=5)
    parser.add_argument("--context", action="store_true", help="Show items context")
    parser.add_argument("--compare", action="store_true", help="Compare all modes")
    parser.add_argument("--show-cost", action="store_true", help="Show relative cost")
    args = parser.parse_args()

    modes = ["filtered","simplified","backoff"] if args.compare else [args.mode]
    for m in modes:
        print(f"## Mode: {m}")
        results = retrieve(args.query, m, args.topk)
        for it in results:
            print(f"- {it['id']} | {it['brand']} | {it['name']} | {it['color']} | size {it['size']}")
        if args.context:
            for it in results[:3]:
                print(f"- {it['name']} (brand: {it['brand']}, color: {it['color']}, size: {it['size']}, id: {it['id']})")
        if args.show_cost:
            print(f"Relative cost: {RELATIVE_COST[m]}")
        print()

if __name__ == "__main__":
    main()
