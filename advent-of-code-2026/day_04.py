barcodes = open("inputs/04.txt").read().splitlines()

def check_period(barcode: str, period: int) -> bool:
    for offset in range(period):
        colour = barcode[offset]
        repetition = period + offset
        while repetition < len(barcode):
            other_colour = barcode[repetition]
            if colour == "?" or other_colour == "?":
                colour = max(colour, other_colour)
            elif other_colour != colour:
                return False
            repetition += period
    return True

def shortest_sequence(barcode: str) -> int:
    period = 1
    while True:
        if check_period(barcode, period):
            return period
        else:
            period += 1

def part_one(barcodes: list[str]) -> int:
    return sum(shortest_sequence(barcode) for barcode in barcodes)

def part_two(barcodes: list[str]) -> int:
    return shortest_sequence(''.join(barcodes))

print(part_one(barcodes))
print(part_two(barcodes))
