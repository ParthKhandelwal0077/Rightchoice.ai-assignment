# User Fetch Script

This script fetches user data from a public API and displays information about users, including filtering users by cities starting with the letter 'S'.

## Prerequisites

- Python 3.x installed on your system
- `requests` library

## Installation

1. Install the required dependency using pip:

```bash
pip install requests
```

Or if you're using Python 3 specifically:

```bash
pip3 install requests
```

## Running the Script

Navigate to the project directory and run:

```bash
python server.py
```

Or if you're using Python 3:

```bash
python3 server.py
```

## What the Script Does

1. Fetches user data from `https://jsonplaceholder.typicode.com/users`
2. Displays all users with their:
   - Name
   - Username
   - Email
   - City
3. Filters and displays only users whose city name starts with the letter 'S'

## Error Handling

The script includes error handling for:
- Network timeouts
- Connection errors
- HTTP errors
- JSON parsing errors
- Other unexpected errors

