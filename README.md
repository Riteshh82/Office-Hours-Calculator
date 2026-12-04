# tcalc

A lightweight Python CLI utility to calculate shift end times and display a live countdown.

## Setup

1. Open your shell configuration file:
   ```bash
   nano ~/.bashrc
   ```
   *(On macOS, run `nano ~/.zshrc` instead.)*

2. Add an alias pointing to `tcalc.py`:
   ```bash
   alias tcalc='python3 /path/to/tcalc.py'
   ```

3. Save and exit `nano` (`Ctrl + O`, `Enter`, `Ctrl + X`), then reload your configuration:
   ```bash
   source ~/.bashrc
   ```
   *(On macOS, run `source ~/.zshrc`.)*

## Usage

```bash
tcalc 10:23 AM
```
