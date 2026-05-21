import argparse
from prng import prng

def main():
    parser = argparse.ArgumentParser(description="PRNG Generator")

    parser.add_argument('--type', required=True, choices=['bytes', 'int', 'uuid'])
    parser.add_argument('--size', type=int, default=16)
    parser.add_argument('--min', type=int)
    parser.add_argument('--max', type=int)
    parser.add_argument('--encoding', default='hex')

    args = parser.parse_args()

    result = prng(
        type=args.type,
        size=args.size,
        min_val=args.min,
        max_val=args.max,
        encoding=args.encoding
    )

    print(result)

if __name__ == "__main__":
    main()