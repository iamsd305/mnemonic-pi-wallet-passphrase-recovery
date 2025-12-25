# BIP-39 Mnemonic Logic Demo (Educational)

This repository demonstrates a Python-based approach to solving a
**constraint-based combinatorial problem** inspired by the BIP-39 mnemonic
standard, for cyrpto wallet like PI wallet..

The project focuses on understanding how mnemonic phrases are structured and
how missing elements can be explored programmatically using logical constraints
and algorithmic reasoning.

> ⚠️ This project is for **educational purposes only**.
> It does NOT contain real wallet data, sensitive information, or attempts to
> bypass cryptographic security.

---

## Problem Overview

BIP-39 mnemonic phrases consist of a fixed number of words selected from a
predefined wordlist, following specific structural and checksum rules.

In scenarios where:
- some words are known,
- some positions are missing,
- and constraints are defined,

the problem can be framed as a **constrained search problem** rather than a
security task.

This repository explores how such a problem can be approached using Python.

---

## What This Project Demonstrates

- Understanding the **structure of BIP-39 mnemonic phrases**
- Translating specification rules into **algorithmic logic**
- Generating combinations for missing positions
- Applying constraints to reduce the search space
- Writing efficient **Python automation** for logical validation
- Thinking in terms of **combinatorics and constrained problem solving**

---

## How the Logic Works (High Level)

1. Known words and their positions are fixed.
2. Missing positions are identified.
3. Possible word combinations are generated from the wordlist.
4. Constraints are applied to eliminate invalid combinations.
5. Remaining candidates are programmatically validated.

This approach highlights how **constraints and structure** dramatically reduce
a seemingly large search space.

---

## Why This Matters

This project is less about cryptography itself and more about:
- problem decomposition,
- learning unfamiliar specifications,
- applying algorithmic thinking,
- and reasoning under constraints.

It reflects how many real-world engineering problems are solved.

---

## What Pi Network Uses (Under the Hood)

Pi Network wallet is NOT custom crypto magic. It is built on well-known standards:

🔹 Core Technologies

- BIP-39 → Mnemonic / Passphrase (24 words)
- SLIP-0010 Ed25519 → Key derivation
- Stellar cryptography → Wallet format
- Coin type: 314159 (Pi’s registered SLIP-0044 number)
- Hashing: SHA-512 (inside BIP-39 seed generation)
- So Pi wallet is:
BIP-39 mnemonic → seed → Ed25519 private key → Stellar public key
---

## Pi Passphrase → Wallet Address (Conceptual Flow)

Let’s start from basics.

🔐 Passphrase (24 words)
- Comes from BIP-39 English wordlist (2048 words)
- 24 words = 256 bits entropy + checksum
- This is NOT random text — checksum matters

🔑 Wallet Address
- Derived mathematically from the private key
- Public key = wallet address
- One-way process (cannot reverse)

🔥 Important:
- Same passphrase = same wallet address forever
- Device, account, app → irrelevant
---
## Final Summary

- Pi wallet = BIP-39 + Ed25519 + Stellar
- Your code correctly replicates Pi’s wallet logic
- Passphrase → seed → private key → public key
- Brute forcing works because of checksum
---
“No match” ≠ wrong code — usually wrong assumption
---
Even if:
Words are correct, 
Code is correct

❌ You may still get no match if:

### Common Reasons:

- ❌ Wrong word order (even 1 misplaced word)
- ❌ Wallet address is not the one derived from that mnemonic
- ❌ Extra space / hidden character
- ❌ You are brute-forcing wrong word positions
(maybe missing word is not 23rd or 24th)
- ❌ Passphrase belongs to a different derivation path
(rare, but possible)
---
## Why This Recovery Method Is Legitimate

- ✔ Pi uses standard cryptography
- ✔ BIP-39 checksum massively reduces search space
- ✔ Wallet address is deterministic
- ✔ No Pi server involvement
- ✔ Entirely offline & cryptographic

This is NOT hacking, 
This is key recovery, just like Bitcoin wallet recovery
---
## Disclaimer

This repository does **not** attempt to:
- break encryption,
- bypass security mechanisms,
- or access protected data.

It is a **logical and educational exercise** meant to understand how standards
like BIP-39 are structured and why secure key management is important.

