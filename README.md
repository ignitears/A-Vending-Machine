# Linkin Park Vending Machine

A modern, dark-themed vending machine application built with Python and [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter). This application allows users to simulate purchasing Linkin Park albums.

## Features

- **Album Selection:** Browse a list of Linkin Park albums with real-time stock and price information.
- **Money Management:** Insert money in denominations of $1, $5, and $10.
- **Stock Tracking:** Automatically updates stock levels and persists them to `albums.json`.
- **Modern UI:** Clean, dark-themed interface using CustomTkinter.

## Prerequisites

- Python 3.x
- `customtkinter` library

## Installation

1.  Clone the repository or download the files.
2.  Install the required library:

    ```bash
    pip install customtkinter
    ```

## Usage

1.  Ensure `albums.json` is in the same directory as `main.py`.
2.  Run the application:

    ```bash
    python main.py
    ```

3.  **To Buy an Album:**
    - Select an album from the list by clicking the checkbox.
    - Add funds using the `+ $1`, `+ $5`, or `+ $10` buttons.
    - Click **Buy**.
    - If successful, the item is dispensed, stock is reduced, and the specific album's inventory is updated in `albums.json`.

## File Structure

- `main.py`: The main application logic and GUI.
- `albums.json`: Data file storing album details (ID, Name, Amount, Cost).
