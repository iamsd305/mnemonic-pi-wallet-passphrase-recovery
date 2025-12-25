from itertools import product
from bip_utils import Bip39SeedGenerator, Bip32Slip10Ed25519, Bip39MnemonicValidator
from stellar_sdk import Keypair

# Load BIP-39 wordlist from a file
def load_bip39_wordlist():
   with open(r"C:\Users\KIIT\Desktop\pi-wallet-passphrase-recovery\bip39_wordlist.txt", "r") as f:
        return [word.strip() for word in f.readlines()]

bip39_wordlist = load_bip39_wordlist()

def generate_wallet_address(mnemonic):
    """Generate a Stellar/Pi Network wallet address from a given mnemonic."""
    try:
        # Validate the mnemonic
        Bip39MnemonicValidator().Validate(mnemonic)

        # Generate seed from mnemonic
        seed_bytes = Bip39SeedGenerator(mnemonic).Generate()

        # Use Ed25519 (Stellar uses this for key derivation)
        bip32_ctx = Bip32Slip10Ed25519.FromSeed(seed_bytes)

        # Derive the wallet address using Pi Network's derivation path
        derived_key = bip32_ctx.DerivePath("m/44'/314159'/0'")

        # Get the private key
        private_key = derived_key.PrivateKey().Raw().ToBytes()

        # Generate Stellar keypair
        keypair = Keypair.from_raw_ed25519_seed(private_key)

        return keypair.public_key

    except Exception:
        return None  # Return None if an error occurs

def recover_missing_words(known_mnemonic_part, correct_wallet_address):
    """Brute-force the last two missing words of the mnemonic."""
    words = known_mnemonic_part.split()  # Split given mnemonic words
    if len(words) != 22:
        print("Error: The given mnemonic part must have exactly 22 words.")
        return

    print("Starting brute-force search for last two words...")

    for word1, word2 in product(bip39_wordlist, repeat=2):
        # Create the full 24-word mnemonic
        full_mnemonic = " ".join(words + [word1, word2])

        # Generate the wallet address
        generated_address = generate_wallet_address(full_mnemonic)

        # Check if it matches the correct wallet address
        if generated_address == correct_wallet_address:
            print(f"\n✅ Found matching words: {word1}, {word2}")
            print(f"🔑 Full mnemonic: {full_mnemonic}")
            return

    print("\n❌ No matching mnemonic found.")

# === User Input ===
known_mnemonic_part = input("Enter your first 22 words of mnemonic: ").strip()
correct_wallet_address = input("Enter your correct wallet address: ").strip()

# Start the recovery process
recover_missing_words(known_mnemonic_part, correct_wallet_address)
