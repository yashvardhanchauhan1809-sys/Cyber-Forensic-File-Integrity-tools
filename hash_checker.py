import hashlib

def get_file_hash(file_path):
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

file_name = input("Enter file path to verify integrity: ")
print("SHA-256 Digital Fingerprint:", get_file_hash(file_name))
