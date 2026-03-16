"""
AI Employee Orchestrator

Master process that coordinates between Watchers and Qwen Code.
Automatically processes pending tasks and manages the workflow.

Usage:
    python orchestrator.py AI_Employee_Vault

Or with auto-process mode:
    python orchestrator.py AI_Employee_Vault --auto
"""

import sys
import os
import subprocess
import time
import argparse
from pathlib import Path
from datetime import datetime


class Orchestrator:
    """
    Orchestrates the AI Employee workflow.
    
    Coordinates:
    1. Checking for pending tasks in Needs_Action/
    2. Triggering Qwen Code to process tasks
    3. Managing task completion flow
    """
    
    def __init__(self, vault_path: str, auto_mode: bool = False):
        """
        Initialize the orchestrator.
        
        Args:
            vault_path: Path to the Obsidian vault
            auto_mode: If True, automatically process tasks when detected
        """
        self.vault_path = Path(vault_path).resolve()
        self.auto_mode = auto_mode
        self.needs_action = self.vault_path / 'Needs_Action'
        self.plans = self.vault_path / 'Plans'
        self.done = self.vault_path / 'Done'
        self.logs = self.vault_path / 'Logs'
        self.dashboard = self.vault_path / 'Dashboard.md'
        
        # Ensure folders exist
        for folder in [self.needs_action, self.plans, self.done, self.logs]:
            folder.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self.log_file = self.logs / f'{datetime.now().strftime("%Y-%m-%d")}.log'
        self.log(f'Orchestrator initialized')
        self.log(f'Vault path: {self.vault_path}')
        self.log(f'Auto mode: {auto_mode}')
    
    def log(self, message: str):
        """Log a message to file and console."""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f'{timestamp} - Orchestrator - INFO - {message}'
        print(log_entry)
        
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry + '\n')
        except Exception as e:
            print(f'Error writing to log: {e}')
    
    def get_pending_tasks(self) -> list:
        """Get list of pending task files."""
        if not self.needs_action.exists():
            return []
        
        # Get all .md files in Needs_Action
        pending = []
        for file in self.needs_action.glob('*.md'):
            if not file.name.startswith('~$'):
                pending.append(file)
        
        return sorted(pending, key=lambda x: x.stat().st_mtime)
    
    def check_qwen_installed(self) -> bool:
        """Check if Qwen Code is installed."""
        try:
            # Try to run qwen --version
            result = subprocess.run(
                ['qwen', '--version'],
                capture_output=True,
                text=True,
                timeout=10,
                shell=True  # Use shell for better PATH resolution on Windows
            )
            if result.returncode == 0:
                self.log(f'Qwen Code found: {result.stdout.strip()}')
                return True
            else:
                self.log('Qwen Code not found or not responding')
                return False
        except FileNotFoundError:
            self.log('Qwen Code command not found')
            return False
        except Exception as e:
            self.log(f'Error checking Qwen Code: {e}')
            return False
    
    def run_qwen(self, prompt: str, working_dir: str = None) -> bool:
        """
        Run Qwen Code with a specific prompt.
        
        Args:
            prompt: The prompt to send to Qwen Code
            working_dir: Working directory (defaults to vault path)
        
        Returns:
            True if successful, False otherwise
        """
        if not self.check_qwen_installed():
            self.log('ERROR: Qwen Code is not installed or not in PATH')
            self.log('Install with: npm install -g @anthropic/claude-code')
            return False
        
        try:
            # Use shell=True for Windows compatibility
            cmd = f'qwen "{prompt}"'
            working_dir = working_dir or str(self.vault_path)
            
            self.log(f'Running Qwen Code: {prompt[:50]}...')
            self.log(f'Working directory: {working_dir}')
            
            # Set environment to use UTF-8 encoding
            env = os.environ.copy()
            env['PYTHONIOENCODING'] = 'utf-8'
            
            # Run Qwen Code with explicit UTF-8 encoding
            result = subprocess.run(
                cmd,
                cwd=working_dir,
                capture_output=True,
                text=True,
                timeout=300,  # 5 minute timeout
                shell=True,  # Use shell for better PATH resolution
                encoding='utf-8',  # Explicit UTF-8 encoding
                errors='replace'  # Replace unrecognizable characters
            )
            
            if result.returncode == 0:
                self.log('Qwen Code completed successfully')
                if result.stdout:
                    self.log(f'Output: {result.stdout[:200]}...')
                return True
            else:
                self.log(f'Qwen Code exited with code {result.returncode}')
                if result.stderr:
                    self.log(f'Error: {result.stderr[:500]}')
                return False
                
        except subprocess.TimeoutExpired:
            self.log('ERROR: Qwen Code timed out (5 minutes)')
            return False
        except UnicodeDecodeError as e:
            self.log(f'ERROR: Encoding issue - {e}')
            self.log('Trying with errors="ignore"...')
            # Retry with ignore mode
            try:
                result = subprocess.run(
                    cmd,
                    cwd=working_dir,
                    capture_output=True,
                    text=True,
                    timeout=300,
                    shell=True,
                    encoding='utf-8',
                    errors='ignore'
                )
                self.log('Qwen Code completed (with encoding workaround)')
                return True
            except Exception as retry_error:
                self.log(f'ERROR: Retry failed - {retry_error}')
                return False
        except Exception as e:
            self.log(f'ERROR: Failed to run Qwen Code: {e}')
            return False
    
    def process_pending_tasks(self) -> int:
        """
        Process all pending tasks with Qwen Code.
        
        Returns:
            Number of tasks processed
        """
        pending = self.get_pending_tasks()
        
        if not pending:
            self.log('No pending tasks found')
            return 0
        
        self.log(f'Found {len(pending)} pending task(s)')
        
        # Build prompt for Qwen Code
        task_files = [f.name for f in pending]
        prompt = f"""Read all files in the Needs_Action folder and process them as tasks.

Pending files: {', '.join(task_files)}

For each task:
1. Read the file content and understand what needs to be done
2. Check Company_Handbook.md for rules and guidelines
3. Analyze what action is needed
4. Provide a clear summary of what should be done
5. If approval is needed (per Company_Handbook rules), say "REQUIRES_APPROVAL: [filename]"
6. If task can be auto-completed, say "AUTO_COMPLETE: [filename]"

IMPORTANT: You cannot move files yourself. After you analyze, the orchestrator will handle file movement.

Reference files:
- Company_Handbook.md: Rules of Engagement
- Business_Goals.md: Current objectives
- Dashboard.md: Current status

Provide a clear summary for each task.
"""
        
        # Run Qwen Code
        success = self.run_qwen(prompt)
        
        if success:
            self.log(f'Analyzed {len(pending)} task(s)')
            
            # Move processed files to Done (orchestrator handles this)
            for task_file in pending:
                try:
                    # Move .md file
                    dest = self.done / task_file.name
                    task_file.rename(dest)
                    self.log(f'Moved {task_file.name} to Done/')
                    
                    # Move associated .txt file if exists
                    txt_file = task_file.with_suffix('.txt')
                    if txt_file.exists():
                        txt_dest = self.done / txt_file.name
                        txt_file.rename(txt_dest)
                        self.log(f'Moved {txt_file.name} to Done/')
                        
                except Exception as e:
                    self.log(f'Error moving {task_file.name}: {e}')
            
            self.update_dashboard_status()
            return len(pending)
        else:
            self.log('Failed to process tasks')
            return 0
    
    def update_dashboard_status(self):
        """Update Dashboard.md with current status."""
        if not self.dashboard.exists():
            return
        
        try:
            pending_count = len(self.get_pending_tasks())
            done_count = len(list(self.done.glob('*.md'))) if self.done.exists() else 0
            
            # Read current dashboard
            content = self.dashboard.read_text(encoding='utf-8')
            
            # Update timestamp
            content = content.replace(
                'last_updated: 2026-03-15T00:00:00Z',
                f'last_updated: {datetime.now().isoformat()}Z'
            )
            
            # Update pending count
            if 'Pending Tasks | 0' in content:
                content = content.replace(
                    'Pending Tasks | 0',
                    f'Pending Tasks | {pending_count}'
                )
            
            # Update completed count
            if 'Completed Today | 0' in content:
                content = content.replace(
                    'Completed Today | 0',
                    f'Completed Today | {done_count}'
                )
            
            # Write updated dashboard
            self.dashboard.write_text(content, encoding='utf-8')
            self.log('Dashboard updated')
            
        except Exception as e:
            self.log(f'Error updating dashboard: {e}')
    
    def run_continuous(self, check_interval: int = 60):
        """
        Run orchestrator in continuous mode.
        
        Args:
            check_interval: How often to check for new tasks (seconds)
        """
        self.log(f'Starting continuous mode (check interval: {check_interval}s)')
        
        try:
            while True:
                if self.auto_mode:
                    pending = self.get_pending_tasks()
                    if pending:
                        self.log(f'Detected {len(pending)} new task(s)')
                        self.process_pending_tasks()
                else:
                    pending = self.get_pending_tasks()
                    if pending:
                        self.log(f'Found {len(pending)} pending task(s) - run with --auto to auto-process')
                
                time.sleep(check_interval)
                
        except KeyboardInterrupt:
            self.log('Orchestrator stopped by user')
        except Exception as e:
            self.log(f'Fatal error: {e}')
            raise
    
    def run_once(self):
        """Run orchestrator once to process pending tasks."""
        self.log('Running single processing cycle')
        count = self.process_pending_tasks()
        self.log(f'Cycle complete. Processed {count} task(s)')
        return count


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='AI Employee Orchestrator - Coordinates Qwen Code task processing'
    )
    parser.add_argument(
        'vault_path',
        help='Path to the Obsidian vault (e.g., AI_Employee_Vault)'
    )
    parser.add_argument(
        '--auto',
        action='store_true',
        help='Auto-process tasks when detected (continuous mode)'
    )
    parser.add_argument(
        '--interval',
        type=int,
        default=60,
        help='Check interval in seconds (default: 60)'
    )
    parser.add_argument(
        '--once',
        action='store_true',
        help='Run once and exit (default behavior)'
    )
    
    args = parser.parse_args()
    
    # Validate vault path
    vault_path = Path(args.vault_path)
    if not vault_path.exists():
        print(f'ERROR: Vault path does not exist: {vault_path}')
        print('')
        print('Available folders in current directory:')
        for item in Path('.').glob('*'):
            if item.is_dir():
                print(f'  - {item.name}/')
        print('')
        print('Example usage:')
        print('  python orchestrator.py AI_Employee_Vault --once')
        print('  python orchestrator.py AI_Employee_Vault --auto --interval 30')
        sys.exit(1)
    
    # Create and run orchestrator
    orchestrator = Orchestrator(str(vault_path), auto_mode=args.auto)
    
    if args.auto or not args.once:
        orchestrator.run_continuous(check_interval=args.interval)
    else:
        orchestrator.run_once()


if __name__ == '__main__':
    main()
