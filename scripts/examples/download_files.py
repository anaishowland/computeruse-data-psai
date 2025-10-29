"""
Example: Download video and DOM snapshot files for specific tasks
"""

from datasets import load_dataset
from huggingface_hub import hf_hub_download
import os

# Load dataset
dataset = load_dataset("anaisleila/computer-use-data-psai")

# Get a hard task
hard_task = next(task for task in dataset['train'] if task['difficulty'] == 'HARD')

print("Downloading files for a HARD task:")
print("="*60)
print(f"Task: {hard_task['task_name']}")
print(f"ID: {hard_task['unique_data_id']}\n")

# Download video
if hard_task['video_file']:
    print("Downloading video...")
    video_path = hf_hub_download(
        repo_id="anaisleila/computer-use-data-psai",
        filename=hard_task['video_file'],
        repo_type="dataset"
    )
    print(f"✓ Video: {video_path}")
    print(f"  Size: {os.path.getsize(video_path) / 1024 / 1024:.2f} MB")

# Download DOM snapshot
if hard_task['dom_snaps_file']:
    print("\nDownloading DOM snapshot...")
    dom_path = hf_hub_download(
        repo_id="anaisleila/computer-use-data-psai",
        filename=hard_task['dom_snaps_file'],
        repo_type="dataset"
    )
    print(f"✓ DOM: {dom_path}")
    print(f"  Size: {os.path.getsize(dom_path) / 1024 / 1024:.2f} MB")

# Screenshots are already embedded
print(f"\n✓ Screenshots: {len(hard_task['screenshots'])} images (embedded in dataset)")

print("\n" + "="*60)
print("Files downloaded successfully!")
print("You can now process these files with your own tools.")

