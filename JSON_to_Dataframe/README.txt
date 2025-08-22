## Project: Converting JSON with Nested Structures into Pandas DataFrames

This project demonstrates how to read a JSON object with nested structures (customers → contacts → orders → order items) and convert it into **clean, tabular DataFrames** using **pandas**.

The script also saves the results into CSV files for further analysis.

## 1. Requirements

Before running, make sure you have Python installed (≥ 3.7).
Install the required library:

```bash
pip install pandas
```

## 2. Files

* `nested_json_to_dataframe.py` → Main Python script
* `README.txt` → Instructions (this file)
* Output files (generated after running the script):

  * `customers.csv`
  * `contacts.csv`
  * `orders.csv`
  * `order_items.csv`

## 3. How to Run in VS Code

1. Open VS Code.
2. Create a new folder (e.g., `json_project`).
3. Place the following files inside:

   * `nested_json_to_dataframe.py`
   * `README.txt` (this file)
4. Open the folder in VS Code (`File > Open Folder`).
5. Open a terminal inside VS Code (\`Ctrl + \`\`).
6. Run the script:

   ```bash
   python nested_json_to_dataframe.py
   ```

## 4. Expected Output

* The script will print **four DataFrames** in the terminal:

  * Customers
  * Contacts
  * Orders
  * Order Items

* It will also create CSV files in the same folder:

  * `customers.csv`
  * `contacts.csv`
  * `orders.csv`
  * `order_items.csv`

Message displayed:

```
CSV files saved successfully!
```

## 5. Customization

* To use your own JSON data:

  * Open `nested_json_to_dataframe.py`.
  * Replace the `data = { ... }` sample JSON with your own JSON object.
  * Or, load JSON from a file:

    ```python
    import json
    with open("data.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    ```

* Re-run the script to regenerate the DataFrames and CSV files.

You are ready to extract **structured data** from **nested JSONs** in VS Code!