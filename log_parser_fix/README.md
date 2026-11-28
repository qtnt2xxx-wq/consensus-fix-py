# Simple Log Parser Tool

A lightweight Python tool for parsing structured log files.

## Features
- Parses structured logs using regex.
- Easy to integrate.
- Includes unit tests.

## Usage
```python
from parser import parse_log_line
line = "2023-10-27 10:00:00 - INFO - System started"
print(parse_log_line(line))
```
