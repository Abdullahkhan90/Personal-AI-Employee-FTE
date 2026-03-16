"""
File System Watcher Module

Monitors a drop folder for new files and creates action files in the Obsidian vault.
This is the Bronze Tier watcher - simple, reliable, and doesn't require API credentials.

Usage:
    python filesystem_watcher.py /path/to/AI_Employee_Vault /path/to/drop_folder
"""

import sys
import time
import shutil
from pathlib import Path
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from base_watcher import BaseWatcher


class DropFolderHandler(FileSystemEventHandler):
    """
    Handles file system events in the drop folder.
    When a new file is created, it's copied to Needs_Action with metadata.
    """
    
    def __init__(self, needs_action_path: Path, log_callback=None):
        """
        Initialize the handler.
        
        Args:
            needs_action_path: Path to the Needs_Action folder
            log_callback: Optional callback for logging
        """
        self.needs_action = needs_action_path
        self.log_callback = log_callback or print
        self.processed_files = set()
    
    def on_created(self, event):
        """
        Called when a file or directory is created.
        """
        if event.is_directory:
            return
        
        source = Path(event.src_path)
        
        # Skip temporary files and already processed files
        if source.name.startswith('~$') or source.name.startswith('.'):
            return
        
        if str(source) in self.processed_files:
            return
        
        # Wait a moment for file to be fully written
        import time
        time.sleep(0.5)
        
        try:
            self.process_file(source)
        except Exception as e:
            self.log_callback(f"Error processing file {source.name}: {e}")
    
    def process_file(self, source: Path):
        """
        Process a new file: copy to Needs_Action and create metadata.
        """
        # Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        dest_name = f"FILE_{timestamp}_{source.name}"
        dest = self.needs_action / dest_name
        
        # Copy the file
        shutil.copy2(source, dest)
        self.processed_files.add(str(source))
        
        # Create metadata file
        self.create_metadata(source, dest)
    
    def create_metadata(self, source: Path, dest: Path):
        """
        Create a metadata .md file describing the dropped file.
        """
        meta_path = dest.with_suffix('.md')
        
        content = f"""---
type: file_drop
original_name: {source.name}
size: {source.stat().st_size}
dropped_at: {datetime.now().isoformat()}
status: pending
---

# File Drop for Processing

A new file has been dropped for processing.

## File Details

- **Original Name:** {source.name}
- **Size:** {self.format_size(source.stat().st_size)}
- **Dropped At:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
- **Location:** `{dest.name}`

## Suggested Actions

- [ ] Review file contents
- [ ] Determine required action
- [ ] Process and move to /Done/

## Notes

<!-- Add notes about how to process this file -->

---
*Automatically created by File System Watcher*
"""
        
        meta_path.write_text(content)
        self.log_callback(f"Created metadata: {meta_path.name}")
    
    @staticmethod
    def format_size(size_bytes: int) -> str:
        """Format file size in human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f} TB"


class FilesystemWatcher(BaseWatcher):
    """
    Filesystem-based watcher using watchdog library.
    Monitors a drop folder for new files.
    """
    
    def __init__(self, vault_path: str, drop_folder: str = None):
        """
        Initialize the filesystem watcher.
        
        Args:
            vault_path: Path to the Obsidian vault
            drop_folder: Path to the drop folder (defaults to vault/Inbox)
        """
        super().__init__(vault_path, check_interval=1)  # Watchdog is event-driven
        
        self.drop_folder = Path(drop_folder) if drop_folder else self.vault_path / 'Inbox'
        self.drop_folder.mkdir(parents=True, exist_ok=True)
        
        self.handler = None
        self.observer = None
    
    def run(self):
        """
        Run the filesystem watcher using watchdog observer.
        """
        self.logger.info(f'Starting {self.__class__.__name__}')
        self.logger.info(f'Vault path: {self.vault_path}')
        self.logger.info(f'Drop folder: {self.drop_folder}')
        
        # Create handler
        self.handler = DropFolderHandler(
            self.needs_action,
            log_callback=self.logger.info
        )
        
        # Setup observer
        self.observer = Observer()
        self.observer.schedule(self.handler, str(self.drop_folder), recursive=False)
        
        try:
            self.observer.start()
            self.logger.info('Watching for new files...')
            
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.logger.info(f'{self.__class__.__name__} stopped by user')
            self.observer.stop()
        except Exception as e:
            self.logger.error(f'Fatal error: {e}')
            self.observer.stop()
            raise
        finally:
            self.observer.join()
    
    # These methods are required by BaseWatcher but not used with watchdog
    def check_for_updates(self) -> list:
        """Not used - watchdog is event-driven."""
        return []
    
    def create_action_file(self, item) -> Path:
        """Not used - handled by DropFolderHandler."""
        pass


def main():
    """
    Main entry point for the filesystem watcher.
    """
    if len(sys.argv) < 2:
        print("Usage: python filesystem_watcher.py <vault_path> [drop_folder]")
        print("\nExample:")
        print("  python filesystem_watcher.py ./AI_Employee_Vault")
        print("  python filesystem_watcher.py ./AI_Employee_Vault ./drop_folder")
        sys.exit(1)
    
    vault_path = sys.argv[1]
    drop_folder = sys.argv[2] if len(sys.argv) > 2 else None
    
    watcher = FilesystemWatcher(vault_path, drop_folder)
    watcher.run()


if __name__ == '__main__':
    main()
