"""
Example: Load and browse the Computer Use Dataset
"""

from datasets import load_dataset
import json

# Load the dataset
print("Loading dataset...")
dataset = load_dataset("anaisleila/computer-use-data-psai")

print(f"✓ Dataset loaded with {len(dataset['train'])} tasks\n")

# Browse a few tasks
print("Sample tasks:")
print("="*60)

for i, task in enumerate(dataset['train'][:3]):
    print(f"\nTask {i+1}:")
    print(f"  ID: {task['unique_data_id']}")
    print(f"  Name: {task['task_name']}")
    print(f"  Category: {task['category']}")
    print(f"  Difficulty: {task['difficulty']}")
    print(f"  Application: {task['application_website']}")
    print(f"  Screenshots: {len(task['screenshots'])} images")
    print(f"  Video file: {task['video_file']}")
    print(f"  DOM snapshot: {task['dom_snaps_file']}")
    
    # Parse metadata
    metadata = json.loads(task['metadata'])
    print(f"  System: {metadata.get('system')} {metadata.get('release')}")
    print(f"  Screen: {metadata.get('screen_width')}x{metadata.get('screen_height')}")
    
    # Parse events
    if task['events']:
        events = json.loads(task['events'])
        print(f"  Events: {len(events)} interactions")

# Show distribution
print(f"\n{'='*60}")
print("Dataset Statistics:")
print("="*60)

categories = {}
difficulties = {}
for task in dataset['train']:
    cat = task['category']
    diff = task['difficulty']
    categories[cat] = categories.get(cat, 0) + 1
    difficulties[diff] = difficulties.get(diff, 0) + 1

print("\nCategories:")
for cat, count in categories.items():
    print(f"  {cat}: {count}")

print("\nDifficulties:")
for diff, count in difficulties.items():
    print(f"  {diff}: {count}")

