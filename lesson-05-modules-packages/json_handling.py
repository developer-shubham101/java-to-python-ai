"""JSON file handling.

JSON is common for config files and API data in ML projects.
Similar to Java's Jackson ObjectMapper.
"""

import json
from pathlib import Path


def demonstrate_json_read_write() -> None:
    """Read and write JSON files."""
    json_file = Path("lesson-05-modules-packages/data/config.json")
    json_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Write JSON
    config = {
        "learning_rate": 0.01,
        "epochs": 10,
        "batch_size": 32,
        "model": "neural_network"
    }
    
    with open(json_file, "w") as f:
        json.dump(config, f, indent=4)
    
    print("1. Written JSON config:")
    print(json.dumps(config, indent=2))
    
    # Read JSON
    print("\n2. Reading JSON config:")
    with open(json_file, "r") as f:
        loaded_config = json.load(f)
        print(f"   Learning rate: {loaded_config['learning_rate']}")
        print(f"   Epochs: {loaded_config['epochs']}")


if __name__ == "__main__":
    print("=" * 60)
    print("JSON Handling")
    print("=" * 60)
    
    demonstrate_json_read_write()

