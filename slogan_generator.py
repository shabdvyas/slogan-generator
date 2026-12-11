#!/usr/bin/env python3
"""Slogan Generator - catchy taglines and slogans for brands and products."""
import argparse, random

TEMPLATES = [
    "{brand} - {adj} {noun}, every day.",
    "Think {adj}. Live {noun}. Choose {brand}.",
    "{brand}: Where {noun} meets {adj}.",
    "Be {adj}. Be {brand}.",
    "{brand} - Made for {noun} lovers.",
    "The {adj} way to {noun}. Only from {brand}.",
    "{brand}. Simply {adj}.",
    "Love {noun}? Love {brand}.",
]
ADJECTIVES = ["smarter", "faster", "brighter", "bolder", "simpler", "fresher", "stronger", "better"]
NOUNS = ["life", "style", "taste", "comfort", "speed", "quality", "fun", "success"]

def generate(brand="YourBrand", count=5, seed=None):
    if seed is not None:
        random.seed(seed)
    return [random.choice(TEMPLATES).format(brand=brand, adj=random.choice(ADJECTIVES), noun=random.choice(NOUNS))
            for _ in range(count)]

def main():
    p = argparse.ArgumentParser(description="Generate slogans for a brand or product.")
    p.add_argument("--brand", default="YourBrand", help="Brand or product name")
    p.add_argument("--count", type=int, default=5)
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args()
    print(f"Slogan Generator  |  brand: {args.brand}\n" + "-" * 45)
    for i, s in enumerate(generate(args.brand, args.count, args.seed), 1):
        print(f"{i}. {s}")

if __name__ == "__main__":
    main()
