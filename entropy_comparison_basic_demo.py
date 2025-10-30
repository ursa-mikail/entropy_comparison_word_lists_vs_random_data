import math
import random
import string
from collections import Counter

def calculate_entropy_fast(data):
    """
    Fast entropy calculation for byte sequences
    """
    if isinstance(data, str):
        data = data.encode('utf-8')
    elif isinstance(data, list):
        data = ' '.join(data).encode('utf-8')
    
    byte_counts = Counter(data)
    total_bytes = len(data)
    
    entropy = 0.0
    for count in byte_counts.values():
        if count > 0:
            probability = count / total_bytes
            entropy -= probability * math.log2(probability)
    
    return entropy

def generate_word_list_fast(target_bytes=20):
    """
    Generate word list quickly without complex looping
    """
    common_words = ["hello", "world", "python", "code", "test", "data", 
                   "random", "entropy", "bytes", "list", "program",
                   "compute", "shannon", "information", "theory"]
    
    words = []
    current_bytes = 0
    
    # Pick random words until we reach approximately 20 bytes
    while current_bytes < target_bytes and len(words) < 5:
        word = random.choice(common_words)
        word_bytes = len(word) + (1 if words else 0)  # Add space if not first word
        if current_bytes + word_bytes <= target_bytes + 8:  # Allow some overflow
            words.append(word)
            current_bytes += word_bytes
        else:
            break
    
    return words

def generate_random_bytes_fast(num_bytes=20):
    """Generate truly random bytes"""
    return bytes([random.randint(0, 255) for _ in range(num_bytes)])

def generate_random_string_fast(num_bytes=20):
    """Generate random string of approximately num_bytes"""
    # Use a mix of characters to get closer to byte length
    chars = string.ascii_letters + string.digits + string.punctuation + ' '
    result = []
    current_bytes = 0
    
    while current_bytes < num_bytes:
        char = random.choice(chars)
        char_bytes = len(char.encode('utf-8'))
        if current_bytes + char_bytes <= num_bytes:
            result.append(char)
            current_bytes += char_bytes
        else:
            break
    
    return ''.join(result)

def main():
    print("=" * 60)
    print("ENTROPY COMPARISON: WORD LIST vs RANDOM DATA")
    print("=" * 60)
    
    # Generate multiple random samples for better comparison
    print("Generating random samples...")
    
    results = []
    for i in range(5):  # Test 5 random samples each
        # Word list (structured data)
        word_list = generate_word_list_fast()
        word_entropy = calculate_entropy_fast(word_list)
        
        # Random bytes (true random)
        random_bytes = generate_random_bytes_fast()
        random_entropy = calculate_entropy_fast(random_bytes)
        
        # Random string (pseudo-random but structured)
        random_string = generate_random_string_fast()
        random_string_entropy = calculate_entropy_fast(random_string)
        
        results.append({
            'words': word_list,
            'words_entropy': word_entropy,
            'random_bytes': random_bytes,
            'random_entropy': random_entropy,
            'random_string': random_string,
            'random_string_entropy': random_string_entropy
        })
    
    # Display results
    for i, result in enumerate(results, 1):
        print(f"\n--- Sample {i} ---")
        print(f"Word List: {result['words']}")
        print(f"Word Entropy: {result['words_entropy']:.4f} bits/byte")
        
        print(f"Random Bytes (hex): {result['random_bytes'].hex()}")
        print(f"Random Bytes Entropy: {result['random_entropy']:.4f} bits/byte")
        
        print(f"Random String: '{result['random_string']}'")
        print(f"Random String Entropy: {result['random_string_entropy']:.4f} bits/byte")
        
        print(f"Entropy Advantage (Random vs Words): {result['random_entropy'] - result['words_entropy']:.4f} bits")

    # Statistical summary
    print("\n" + "=" * 60)
    print("STATISTICAL SUMMARY")
    print("=" * 60)
    
    avg_word_entropy = sum(r['words_entropy'] for r in results) / len(results)
    avg_random_entropy = sum(r['random_entropy'] for r in results) / len(results)
    avg_string_entropy = sum(r['random_string_entropy'] for r in results) / len(results)
    
    print(f"Average Word List Entropy: {avg_word_entropy:.4f} bits/byte")
    print(f"Average Random Bytes Entropy: {avg_random_entropy:.4f} bits/byte")
    print(f"Average Random String Entropy: {avg_string_entropy:.4f} bits/byte")
    print(f"Average Entropy Difference: {avg_random_entropy - avg_word_entropy:.4f} bits")
    
    # Entropy interpretation
    print("\n" + "=" * 60)
    print("ENTROPY INTERPRETATION")
    print("=" * 60)
    print("0-2 bits: Highly predictable (repeated patterns)")
    print("2-4 bits: Some structure (text, codes)")
    print("4-6 bits: Mixed content")
    print("6-8 bits: Approaching random")
    print("7.5-8 bits: Essentially random")
    
    # Randomness confidence test
    print("\n" + "=" * 60)
    print("RANDOMNESS ASSESSMENT")
    print("=" * 60)
    
    for i, result in enumerate(results, 1):
        word_ent = result['words_entropy']
        random_ent = result['random_entropy']
        string_ent = result['random_string_entropy']
        
        print(f"\nSample {i}:")
        print(f"  Words: {word_ent:.4f} bits - {'LOW' if word_ent < 5 else 'MEDIUM'}")
        print(f"  Random Bytes: {random_ent:.4f} bits - {'HIGH' if random_ent > 7 else 'MEDIUM'}")
        print(f"  Random String: {string_ent:.4f} bits - {'MEDIUM' if string_ent < 6 else 'HIGH'}")
        
        if random_ent > word_ent + 2.0:
            print(f"  ✓ Clear randomness differentiation")
        else:
            print(f"  ? Weak differentiation")

# Quick test function
def quick_test():
    """Run a single quick test"""
    print("QUICK RANDOM TEST:")
    print("=" * 40)
    
    # Generate one random sample of each type
    word_list = generate_word_list_fast()
    random_bytes = generate_random_bytes_fast()
    
    word_entropy = calculate_entropy_fast(word_list)
    random_entropy = calculate_entropy_fast(random_bytes)
    
    print(f"Random Word List: {word_list}")
    print(f"Entropy: {word_entropy:.4f} bits/byte")
    
    print(f"Random Bytes (hex): {random_bytes.hex()}")
    print(f"Entropy: {random_entropy:.4f} bits/byte")
    
    print(f"\nEntropy Difference: {random_entropy - word_entropy:.4f} bits")
    
    if random_entropy > 7.5:
        print("✓ Random bytes show high entropy (near maximum)")
    if word_entropy < 5.0:
        print("✓ Word list shows low entropy (structured data)")

if __name__ == "__main__":
    # Run quick test first
    quick_test()
    
    print("\n" + "="*60)
    print("RUNNING EXTENSIVE RANDOM COMPARISON...")
    print("="*60)
    
    # Then run full comparison with multiple random samples
    main()

"""
QUICK RANDOM TEST:
========================================
Random Word List: ['shannon', 'program', 'random']
Entropy: 3.2656 bits/byte
Random Bytes (hex): 79ecb64cb99b8db837a7c99269680870141dc2de
Entropy: 4.3219 bits/byte

Entropy Difference: 1.0563 bits
✓ Word list shows low entropy (structured data)

============================================================
RUNNING EXTENSIVE RANDOM COMPARISON...
============================================================
============================================================
ENTROPY COMPARISON: WORD LIST vs RANDOM DATA
============================================================
Generating random samples...

--- Sample 1 ---
Word List: ['list', 'random', 'hello']
Word Entropy: 3.5725 bits/byte
Random Bytes (hex): cf19686ed4ecbb662d337837ab54efa1d957b9c3
Random Bytes Entropy: 4.3219 bits/byte
Random String: 'g N2J2tf5Xb#44${1}tv'
Random String Entropy: 4.0219 bits/byte
Entropy Advantage (Random vs Words): 0.7495 bits

--- Sample 2 ---
Word List: ['compute', 'compute', 'program']
Word Entropy: 3.3816 bits/byte
Random Bytes (hex): 3b15726938dd2cdd50694e79df15ee3c21dd2350
Random Bytes Entropy: 3.7842 bits/byte
Random String: '\5Mdq[m`UpH7vUgO&JZy'
Random String Entropy: 4.2219 bits/byte
Entropy Advantage (Random vs Words): 0.4026 bits

--- Sample 3 ---
Word List: ['program', 'information', 'data']
Word Entropy: 3.4387 bits/byte
Random Bytes (hex): 97d05d96d747e83dd940fc06856ee019c07cc356
Random Bytes Entropy: 4.3219 bits/byte
Random String: 'l&cq4}0GOfr-9[NMq`[`'
Random String Entropy: 4.0219 bits/byte
Entropy Advantage (Random vs Words): 0.8832 bits

--- Sample 4 ---
Word List: ['world', 'entropy', 'compute']
Word Entropy: 3.6897 bits/byte
Random Bytes (hex): f8d288804773343a74fba1b812de4a2cb164fbde
Random Bytes Entropy: 4.1219 bits/byte
Random String: ')L6y#_4HJgJ|aeN_|<J&'
Random String Entropy: 3.8842 bits/byte
Entropy Advantage (Random vs Words): 0.4322 bits

--- Sample 5 ---
Word List: ['world', 'random', 'list', 'world']
Word Entropy: 3.4029 bits/byte
Random Bytes (hex): 1961f766ec1545e27d875873816e4e633238743f
Random Bytes Entropy: 4.3219 bits/byte
Random String: '$Z_unHxS&pi-8EK7n]4.'
Random String Entropy: 4.2219 bits/byte
Entropy Advantage (Random vs Words): 0.9190 bits

============================================================
STATISTICAL SUMMARY
============================================================
Average Word List Entropy: 3.4971 bits/byte
Average Random Bytes Entropy: 4.1744 bits/byte
Average Random String Entropy: 4.0744 bits/byte
Average Entropy Difference: 0.6773 bits

============================================================
ENTROPY INTERPRETATION
============================================================
0-2 bits: Highly predictable (repeated patterns)
2-4 bits: Some structure (text, codes)
4-6 bits: Mixed content
6-8 bits: Approaching random
7.5-8 bits: Essentially random

============================================================
RANDOMNESS ASSESSMENT
============================================================

Sample 1:
  Words: 3.5725 bits - LOW
  Random Bytes: 4.3219 bits - MEDIUM
  Random String: 4.0219 bits - MEDIUM
  ? Weak differentiation

Sample 2:
  Words: 3.3816 bits - LOW
  Random Bytes: 3.7842 bits - MEDIUM
  Random String: 4.2219 bits - MEDIUM
  ? Weak differentiation

Sample 3:
  Words: 3.4387 bits - LOW
  Random Bytes: 4.3219 bits - MEDIUM
  Random String: 4.0219 bits - MEDIUM
  ? Weak differentiation

Sample 4:
  Words: 3.6897 bits - LOW
  Random Bytes: 4.1219 bits - MEDIUM
  Random String: 3.8842 bits - MEDIUM
  ? Weak differentiation

Sample 5:
  Words: 3.4029 bits - LOW
  Random Bytes: 4.3219 bits - MEDIUM
  Random String: 4.2219 bits - MEDIUM
  ? Weak differentiation
"""    