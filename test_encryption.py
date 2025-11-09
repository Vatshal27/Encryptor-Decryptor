#!/usr/bin/env python3
"""
Simple test script to debug file encryption/decryption format issues
"""

import os
import hashlib
from Crypto.Cipher import AES

def test_encryption_decryption():
    """Test encryption and decryption with a simple file"""
    
    # Create a test file
    test_content = b"This is a test file content for encryption testing."
    test_filename = "test.txt"
    
    print("🧪 Testing file encryption/decryption...")
    print(f"📁 Original file: {test_filename}")
    print(f"📁 Original content: {test_content}")
    print(f"📁 Original size: {len(test_content)} bytes")
    
    # Generate password and key
    password = "test_password_123"
    key = hashlib.sha256(password.encode()).digest()
    print(f"🔑 Password: {password}")
    print(f"🔑 Key length: {len(key)} bytes")
    
    # Encrypt
    print("\n🔒 ENCRYPTION:")
    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(test_content)
    encrypted_data = cipher.nonce + tag + ciphertext
    print(f"🔒 Nonce length: {len(cipher.nonce)} bytes")
    print(f"🔒 Tag length: {len(tag)} bytes")
    print(f"🔒 Ciphertext length: {len(ciphertext)} bytes")
    print(f"🔒 Total encrypted length: {len(encrypted_data)} bytes")
    
    # Save encrypted file
    encrypted_filename = "test.txt.enc"
    with open(encrypted_filename, "wb") as f:
        f.write(encrypted_data)
    print(f"🔒 Saved encrypted file: {encrypted_filename}")
    
    # Decrypt
    print("\n🔓 DECRYPTION:")
    with open(encrypted_filename, "rb") as f:
        encrypted_data_read = f.read()
    
    print(f"🔓 Read encrypted file size: {len(encrypted_data_read)} bytes")
    
    # Extract components
    nonce = encrypted_data_read[:16]
    tag = encrypted_data_read[16:32]
    ciphertext = encrypted_data_read[32:]
    
    print(f"🔓 Extracted nonce length: {len(nonce)} bytes")
    print(f"🔓 Extracted tag length: {len(tag)} bytes")
    print(f"🔓 Extracted ciphertext length: {len(ciphertext)} bytes")
    
    # Decrypt
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    decrypted_data = cipher.decrypt_and_verify(ciphertext, tag)
    
    print(f"🔓 Decrypted content: {decrypted_data}")
    print(f"🔓 Decrypted size: {len(decrypted_data)} bytes")
    
    # Save decrypted file
    decrypted_filename = "test_decrypted.txt"
    with open(decrypted_filename, "wb") as f:
        f.write(decrypted_data)
    print(f"🔓 Saved decrypted file: {decrypted_filename}")
    
    # Verify
    print("\n✅ VERIFICATION:")
    print(f"✅ Original == Decrypted: {test_content == decrypted_data}")
    print(f"✅ Original size == Decrypted size: {len(test_content) == len(decrypted_data)}")
    
    # Clean up
    os.remove(encrypted_filename)
    os.remove(decrypted_filename)
    print("\n🧹 Cleaned up test files")

if __name__ == "__main__":
    test_encryption_decryption()
