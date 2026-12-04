from itertools import count

barcodes = open("inputs/04.txt").read().splitlines()

def check_period(barcode: str, period: int) -> bool:
    return all(len(set(barcode[offset::period]) - {"?"}) <= 1 for offset in range(period))

def shortest_sequence(barcode: str) -> int:
    return next(p for p in count(1) if check_period(barcode, p))

def part_one(barcodes: list[str]) -> int:
    return sum(shortest_sequence(barcode) for barcode in barcodes)

def part_two(barcodes: list[str]) -> int:
    return shortest_sequence(''.join(barcodes))

print(part_one(barcodes))
print(part_two(barcodes))
