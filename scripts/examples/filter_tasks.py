"""
Example: Filter and analyze tasks by various criteria
"""

from datasets import load_dataset
import json

# Load dataset
dataset = load_dataset("anaisleila/computer-use-data-psai")

print("Dataset Filtering Examples")
print("="*60)

# Filter by difficulty
hard_tasks = dataset['train'].filter(lambda x: x['difficulty'] == 'HARD')
print(f"\nHARD tasks: {len(hard_tasks)}")

# Filter by category
browser_tasks = dataset['train'].filter(lambda x: x['category'] == 'BROWSER_TASK')
print(f"BROWSER tasks: {len(browser_tasks)}")

# Filter by OS
windows_tasks = dataset['train'].filter(lambda x: x['os'] == 'WINDOWS')
print(f"WINDOWS tasks: {len(windows_tasks)}")

# Filter by application
chrome_tasks = dataset['train'].filter(
    lambda x: 'chrome' in x['application_website'].lower()
)
print(f"Chrome tasks: {len(chrome_tasks)}")

# Find tasks with reasoning steps
with_reasoning = dataset['train'].filter(
    lambda x: len(json.loads(x['events'])) > 0 if x['events'] else False
)
print(f"Tasks with events: {len(with_reasoning)}")

# Complex filter: Hard browser tasks on Windows
complex_filter = dataset['train'].filter(
    lambda x: (
        x['difficulty'] == 'HARD' and
        x['category'] == 'BROWSER_TASK' and
        x['os'] == 'WINDOWS'
    )
)
print(f"\nHARD + BROWSER + WINDOWS tasks: {len(complex_filter)}")

# Show sample
if len(complex_filter) > 0:
    sample = complex_filter[0]
    print(f"\nSample task:")
    print(f"  {sample['task_name']}")
    print(f"  Application: {sample['application_website']}")
    print(f"  Screenshots: {len(sample['screenshots'])}")

print("\n" + "="*60)
print("You can combine filters to find exactly the tasks you need!")

