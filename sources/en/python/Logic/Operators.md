---
title: Operators | VEX V5 - Python API
description: Explore the Python API reference for operators used with VEX V5. Find detailed descriptions for operators, usage, and examples.
---

```{highlight} python
:linenothreshold: 5
```
# Operators

```{contents}
:local: true
```

## Introduction

Operators in Python are special symbols and keywords that allow you to perform operations on values and variables. They encompass a wide range of functionalities—from arithmetic and comparison to logical, bitwise, and assignment operations. Mastering these operators is essential for constructing expressive and efficient Python code, as they form the foundation of nearly every computation or decision-making process in your programs. Below, you’ll find concise examples for each operator to help you understand their usage and expected outcomes.	

### Arithmetic 

| Name | Symbol | Operator | Example |
| --- | :--: | :--: | --- |
| Addition | <code>+</code> | <code>a + b</code> | <code>5 + 3 # 8</code> |
| Division | <code>/</code> | <code>a / b</code> | <code>10 / 4 # 2.5  (always returns a float)</code> |
| Exponentiation | <code>**</code> | <code>a ** b</code> | <code>2 ** 3 # 8</code> |
| Floor Division | <code>//</code> | <code>a // b</code> | <code>10 // 4 # 2    (always returns an integer)</code> |
| Modulo | <code>%</code> | <code>a % b</code> | <code>10 % 4 # 2</code> |
| Multiplication | <code>*</code> | <code>a * b</code> | <code>5 * 3 # 15</code> |
| Negation | <code>-</code> | <code>- a</code> | <code>- 5 # -5</code> |
| Subtraction | <code>-</code> | <code>a - b</code> | <code>10 - 3 # 7</code> |

### Augmented Arithmetic

| Name | Symbol | Operator | Example |
| --- | :--: | :--: | --- |
| Addition | <code>+=</code> | <code>a += b</code> | <code>a = 5</code><br><code>b = 3</code><br><code>a += b # a = 8</code> |
| Division | <code>/=</code> | <code>a /= b</code> | <code>a = 10</code><br><code>b = 4</code><br><code>a /= b # a = 2.5</code> |
| Exponentiation | <code>**=</code> | <code>a **= b</code> | <code>a = 2</code><br><code>b = 3</code><br><code>a **= b # a = 8</code> |
| Floor Division | <code>//=</code> | <code>a //= b</code> | <code>a = 10</code><br><code>b = 4</code><br><code>a //= b # a = 2</code> |
| Modulus | <code>%=</code> | <code>a %= b</code> | <code>a = 10</code><br><code>b = 3</code><br><code>a %= b # a = 1</code> |
| Multiplication | <code>*=</code> | <code>a *= b</code> | <code>a = 2</code><br><code>b = 3</code><br><code>a *= b # a = 6</code> |
| Subtraction | <code>-=</code> | <code>a -= b</code> | <code>a = 10</code><br><code>b = 4</code><br><code>a -= b # a = 6</code> |

### Comparison

| Name | Symbol | Operator | Example |
| --- | :--: | :--: | --- |
| Equality | <code>==</code> | <code>a == b</code> | <code>5 == 5 # True</code> |
| Inequality | <code>!=</code> | <code>a != b</code> | <code>5 != 10 # True</code> |
| Greater Than | <code>></code> | <code>a > b</code> | <code>10 > 5 # True</code> |
| Greater Than or Equal | <code>>=</code> | <code>a >= b</code> | <code>10 >= 5 # True</code> |
| Less Than | <code><</code> | <code>a < b</code> | <code>5 < 10 # True</code> |
| Less Than or Equal | <code><=</code> | <code>a <= b</code> | <code>5 <= 5 # True</code> |
| Chained Comparison | <code>varies</code> | <code>a < b < c</code> | <code>1 < 2 < 3 # True (1 < 2) and (2 < 3)</code> |

### Logical

| Name                   | Symbol     | Example   |
|------------------------|:----------:|:-----------------------|
| False                  | <code>False</code>    | Certain values are defined to be <code>False</code>, including:<ul><li><code>None</code></li><li><code>False</code></li><li>Numeric zero of any type: <code>0</code>, <code>0.0</code>, <code>0j</code></li><li>Empty sequences and collections: <code>''</code> (empty string), <code>[]</code> (empty list), <code>()</code> (empty tuple), <code>{}</code> (empty dictionary), <code>set()</code>, etc.</li></ul> |
| True                   | <code>True</code>     | Any object that is not explicitly <code>False</code> is considered <code>True</code>. For instance, non-empty strings, non-zero numbers, non-empty lists, and even custom objects (unless they override the truth value methods to return <code>False</code>) are treated as <code>True</code>. |
---
| Name                   | Symbol     | Operator     |     Example        |
|------------------------|:----------:|:------------:|--------------------|
| Identity               | <code>is</code>       | <code>a is b</code> |  <code>[1] is [1] # False</code> |
| Not Identity           | <code>is not</code>   | <code>a is not b</code> | <code>5 is not 10 # True</code> |
| Logical AND            | <code>and</code>      | <code>a and b</code> | <code>True and False # False</code>|
| Logical Negation       | <code>not</code>      | <code>not a</code> | <code>not False # True</code> |
| Logical OR             | <code>or</code>       | <code>a or b</code> | <code>False or True # True</code> |
| Conditional Expression | <code>if else</code>  | <code>x if condition else y</code> | <code>"Yes" if 5 > 3 else "No" # "Yes"</code> |

### Sequences (Lists, Tuples, Strings)

| Name | Symbol | Operator | Example |
| --- | :--: | :--: | --- |
| Concatenation | <code>+</code> | <code>seq1 + seq2</code> | <code>[1, 2] + [3, 4] # [1, 2, 3, 4]</code> |
| Slice Assignment |  | <code>seq[i:j] = values</code> | <code>lst = [1, 2, 3, 4]</code><br><code>lst[1:3] = [20, 30] # lst = [1, 20, 30, 4]</code> |
| Slice Deletion |  | <code>del seq[i:j]</code> | <code>lst = [1, 2, 3, 4]</code><br><code>del lst[1:3] # lst = [1, 4]</code> |
| Slicing |  | <code>seq[i:j]</code> | <code>lst = [1, 2, 3, 4]</code><br><code>lst[1:3] # [2, 3]</code> |

### Dictionaries (Mappings)

| Name | Symbol | Operator | Example |
| --- | :--: | :--: | --- |
| Indexed Assignment |  | <code>obj[k] = v</code> | <code>d = {}</code><br><code>d['a'] = 1 # d = {'a': 1}</code> |
| Indexed Deletion |  | <code>del obj[k]</code> | <code>d = {'a': 1}</code><br><code>del d['a'] # d =  {}</code> |
| Indexing |  | <code>obj[k]</code> | <code>d = {'a': 1}</code><br><code>d['a'] # 1</code> |

### String Formatting

| Name | Symbol | Operator | Example |
| --- | :--: | :--: | --- |
String Formatting|	%	| <code>s % obj</code>	| <code>str = "Hello, %(name)s" % {"name": "Alice"}    # str = 'Hello, Alice'</code> |

### Membership

| Name | Symbol | Operator | Example |
| --- | :--: | :--: | --- |
| Containment Test | <code>in</code> | <code>obj in seq</code> | <code>'a' in 'cat' # True</code> |
| Membership Negation (Not In) | <code>not in</code> | <code>a not in b</code> | <code>'x' not in 'hello' # True</code> |

### Bitwise

| Name | Symbol | Operator | Example |
| --- | :--: | :--: | --- |
| Bitwise And | <code>&</code> | <code>a & b</code> | <code>6 & 3 # 2 (0b110 & 0b011 = 0b010)</code> |
| Bitwise Exclusive Or (XOR) | <code>^</code> | <code>a ^ b</code> | <code>6 ^ 3 # 5 (0b110 ^ 0b011 = 0b101)</code> |
| Bitwise Inversion (NOT) | <code>~</code> | <code>~ a</code> | <code>~5 # -6 (~0b101 yields -6 in two's complement)</code> |
| Bitwise Or | <code>\|</code> | <code>a \| b</code> | <code>6 \| 3 # 7 (0b110 \| 0b011 = 0b111)</code> |
| Left Shift | <code><<</code> | <code>a << b</code> | <code>2 << 3 # 16 (0b10 << 3 becomes 0b10000)</code> |
| Right Shift | <code>>></code> | <code>a >> b</code> | <code>16 >> 2 # 4 (0b10000 >> 2 becomes 0b100)</code> |

### Augmented Bitwise

| Name | Symbol | Operator | Example |
| --- | :--: | :--: | --- |
| Augmented Bitwise And | <code>&=</code> | <code>a &= b</code> | <code>a = 6</code><br><code>b = 3</code><br><code>a &= b # a = 2 (0b110 & 0b011 = 0b010)</code> |
| Augmented Bitwise Exclusive Or (XOR) | <code>^=</code> | <code>a ^= b</code> | <code>a = 6</code><br><code>b = 3</code><br><code>a ^= b # a = 5 (0b110 ^ 0b011 = 0b101)</code> |
| Augmented Bitwise Or | <code>\|=</code> | <code>a \|= b</code> | <code>a = 6</code><br><code>b = 3</code><br><code>a \|= b # a = 7 (0b110 \| 0b011 = 0b111)</code> |
| Augmented Left Shift | <code><<=</code> | <code>a <<= b</code> | <code>a = 5</code><br><code>b = 2</code><br><code>a <<= b # a = 20 (5 << 2 equals 5 * 2²)</code> |
| Augmented Right Shift | <code>>>=</code> | <code>a >>= b</code> | <code>a = 20</code><br><code>b = 2</code><br><code>a >>= b # a = 5 (20 >> 2 equals 20 // 2²)</code> |