"""
Bootstrap script to initialize the project directory structure.

This script reads the settings from the configuration file and ensures that the
necessary directories (root data, inbox, and export) exist.
"""

import os
from src.io_utils import read_json, ensure_dir

def main():
    """Main entry point for the bootstrap script."""
    # Read configuration settings
    settings = read_json("config/settings.json")
    
    # Ensure all required directories exist
    ensure_dir(settings["root_data_dir"])
    ensure_dir(settings["inbox_dir"])
    ensure_dir(settings["export_dir"])
    
    print("[OK] Pastas base confirmadas:")
    print(" -", settings["root_data_dir"])
    print(" -", settings["inbox_dir"])
    print(" -", settings["export_dir"])

if __name__ == "__main__":
    main()
