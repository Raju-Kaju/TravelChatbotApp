#!/usr/bin/env python3
"""
Simple script to check what collections exist in your ChromaDB
"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv()

import chromadb
from chromadb.config import Settings

path = os.getenv('CHROMA_DB_PATH')
print(f"Checking database at: {path}")
print("=" * 70)
print()

if not os.path.exists(path):
    print(f"❌ ERROR: Path does not exist: {path}")
    sys.exit(1)

try:
    # Use same initialization as vector_store_service.py
    client = chromadb.PersistentClient(
        path=path,
        settings=Settings(
            anonymized_telemetry=False,
            allow_reset=True
        )
    )
    print("✓ Connected to ChromaDB")
except Exception as e:
    print(f"❌ ERROR connecting to ChromaDB: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()

# List all collections
try:
    collections = client.list_collections()
    print(f"Found {len(collections)} collection(s):")
    print()
    
    if len(collections) == 0:
        print("  ⚠️  NO COLLECTIONS FOUND!")
        print()
        print("  The database exists but has no collections.")
        print("  This means documents haven't been indexed yet.")
        print()
        print("  ACTION NEEDED:")
        print("  - Check if your indexing service ran successfully")
        print("  - Look at indexing service logs for errors")
        print("  - Re-run the indexing process")
    else:
        for col in collections:
            print(f"  📁 Collection: '{col.name}'")
            count = col.count()
            print(f"     Documents: {count}")
            
            if count > 0:
                # Show sample
                try:
                    sample = col.get(limit=2, include=['metadatas', 'documents'])
                    print(f"     Sample documents:")
                    for i, (meta, doc) in enumerate(zip(sample['metadatas'], sample['documents'])):
                        filename = meta.get('filename', meta.get('source', 'Unknown'))
                        print(f"       {i+1}. {filename}")
                        print(f"          {doc[:80]}...")
                except Exception as e:
                    print(f"     (Could not retrieve sample: {e})")
            print()
    
    print("=" * 70)
    print()
    
    # Provide recommendations
    if len(collections) == 0:
        print("❌ ISSUE: Database is empty - no collections")
        print()
        print("NEXT STEPS:")
        print("1. Check your Google Drive indexing service")
        print("2. Verify it's pointing to this database path")
        print("3. Run the indexing process to populate the database")
        
    elif not any(c.name == "documents" for c in collections):
        print("⚠️  ISSUE: No collection named 'documents'")
        print()
        print("The chatbot looks for collection 'documents' but found:")
        for c in collections:
            print(f"  - '{c.name}' ({c.count()} documents)")
        print()
        print("SOLUTION OPTIONS:")
        print()
        print("Option 1: Update chatbot to use existing collection")
        print("  Edit: backend/services/vector_store_service.py")
        print("  Line ~49: Change collection_name='documents' to")
        print(f"           collection_name='{collections[0].name}'")
        print()
        print("Option 2: Re-index with collection name 'documents'")
        print("  Update your indexing service to use collection 'documents'")
        
    else:
        # Found 'documents' collection
        docs_col = [c for c in collections if c.name == "documents"][0]
        if docs_col.count() == 0:
            print("⚠️  ISSUE: 'documents' collection exists but is EMPTY")
            print()
            print("The collection was created but no documents were added.")
            print("Check your indexing service logs for errors.")
        else:
            print("✅ SUCCESS: Found 'documents' collection with data!")
            print(f"   {docs_col.count()} documents ready to search")
            print()
            print("Your chatbot should work now. Try asking:")
            print('  "What are my Hawaii travel plans?"')

except Exception as e:
    print(f"❌ ERROR listing collections: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)