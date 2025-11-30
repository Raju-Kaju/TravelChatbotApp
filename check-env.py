#!/usr/bin/env python3
"""
Check .env file configuration
"""

import os
from pathlib import Path

print("=" * 70)
print("Checking .env Configuration")
print("=" * 70)
print()

# Check if .env exists
backend_dir = Path(__file__).parent / 'backend'
env_file = backend_dir / '.env'

print(f"Looking for .env at: {env_file}")
print(f"Exists: {env_file.exists()}")
print()

if not env_file.exists():
    print("❌ ERROR: .env file does NOT exist!")
    print()
    print("SOLUTION:")
    print("1. Create the .env file:")
    print(f"   cd backend")
    print(f"   cp .env.example .env")
    print()
    print("2. Edit it with your settings:")
    print(f"   nano .env")
    print()
    print("3. Add your paths:")
    print("   OPENAI_API_KEY=sk-your-key-here")
    print("   CHROMA_DB_PATH=/home/rajutinni/lab/googleDriveSemanticSearch/data/chroma_db")
else:
    print("✓ .env file exists")
    print()
    print("Contents:")
    print("-" * 70)
    
    # Read and display (hiding sensitive data)
    with open(env_file) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                if '=' in line:
                    key, value = line.split('=', 1)
                    if 'KEY' in key or 'SECRET' in key:
                        # Hide sensitive values
                        if value and len(value) > 10:
                            print(f"{key}={value[:15]}...")
                        else:
                            print(f"{key}=<not set>")
                    else:
                        print(f"{key}={value}")
    print("-" * 70)
    print()
    
    # Test loading with dotenv
    print("Testing dotenv loading...")
    from dotenv import load_dotenv
    
    # Change to backend directory to load .env
    os.chdir(backend_dir)
    load_dotenv()
    
    chroma_path = os.getenv('CHROMA_DB_PATH')
    openai_key = os.getenv('OPENAI_API_KEY')
    
    print(f"CHROMA_DB_PATH: {chroma_path}")
    print(f"OPENAI_API_KEY: {'Set ✓' if openai_key else 'Not set ✗'}")
    
    if not chroma_path:
        print()
        print("❌ ERROR: CHROMA_DB_PATH is not set in .env")
        print()
        print("SOLUTION:")
        print("Edit backend/.env and add:")
        print("CHROMA_DB_PATH=/home/rajutinni/lab/googleDriveSemanticSearch/data/chroma_db")
    elif not os.path.exists(chroma_path):
        print()
        print(f"⚠️  WARNING: CHROMA_DB_PATH points to non-existent directory")
        print(f"Path: {chroma_path}")
        print(f"Exists: False")
    else:
        print()
        print(f"✓ CHROMA_DB_PATH is valid and exists")

print()
print("=" * 70)