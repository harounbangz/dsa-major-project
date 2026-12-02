
import heapq

# Create a node for the Huffman tree
class HuffmanNode:

    def __init__(self, symbol, frequency):
        self.symbol = symbol
        self.frequency = frequency
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.frequency < other.frequency

# Build the Huffman tree
def build_huffman_tree(frequencies):

    priority_queue = []

    for symbol, frequency in frequencies.items():

        node = HuffmanNode(symbol, frequency)
        heapq.heappush(priority_queue, node)

    while len(priority_queue) > 1:

        left = heapq.heappop(priority_queue)
        right = heapq.heappop(priority_queue)

        parent = HuffmanNode(
            None,
            left.frequency + right.frequency
        )

        parent.left = left
        parent.right = right

        heapq.heappush(priority_queue, parent)

    return heapq.heappop(priority_queue)

# Generate Huffman codes
def generate_codes(root, code="", codes=None):

    if codes is None:
        codes = {}

    if root is None:
        return codes

    if root.symbol is not None:
        codes[root.symbol] = code or "0"
        return codes

    generate_codes(root.left, code + "0", codes)
    generate_codes(root.right, code + "1", codes)

    return codes

# Calculate encoded file length
def calculate_encoded_length(frequencies, codes):

    total_bits = 0

    for symbol, frequency in frequencies.items():

        total_bits += frequency * len(codes[symbol])

    return total_bits

# Main program
def main():

    frequencies = {
        "a": 2,
        "b": 4,
        "c": 8,
        "d": 16,
        "e": 16
    }

    print("=" * 50)
    print("         HUFFMAN CODING PROGRAM")
    print("=" * 50)

    root = build_huffman_tree(frequencies)

    codes = generate_codes(root)

    print("\nHUFFMAN CODES")

    for symbol in frequencies:

        print(
            f"Symbol: {symbol} | "
            f"Frequency: {frequencies[symbol]} | "
            f"Code: {codes[symbol]}"
        )

    total_bits = calculate_encoded_length(
        frequencies, codes
    )

    print("\nTotal frequency:",
          sum(frequencies.values()))

    print("Encoded file length:",
          total_bits, "bits")

    print("\nHuffman coding completed.")

if __name__ == "__main__":
    main()