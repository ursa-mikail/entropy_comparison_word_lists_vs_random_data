# Entropy Comparison: Word Lists vs Random Data

This project demonstrates how entropy can distinguish between structured language and random data.

## Overview

The program compares Shannon entropy between:
- **Structured data**: Word lists from NLTK corpus
- **Random data**: Truly random byte sequences

## Key Findings

- **Word Lists**: Low entropy (3-5 bits/byte) due to language patterns
- **Random Bytes**: High entropy (7.5-8 bits/byte) with uniform distribution
- **Clear Difference**: 3-4 bits entropy gap proves randomness

## Requirements

```bash
pip install nltk
```

## Usage
```python
python entropy_comparison_basic_demo.py	
python nltk_entropy_analysis_comparison.py
```

The program automatically downloads NLTK data and runs comparisons with configurable word length constraints.

Entropy Interpretation
```
0-4 bits: Highly structured (language, patterns)

4-6 bits: Mixed content

6-8 bits: Approaching random

7.5-8 bits: Essentially random
```

## Result
Random data consistently shows significantly higher entropy, making it easily distinguishable from structured language.

