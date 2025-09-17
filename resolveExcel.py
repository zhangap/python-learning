import pandas as pd


def excel_to_json(excel_path, json_path):
    # Read the Excel file
    df = pd.read_excel(excel_path)

    # Convert the DataFrame to JSON and save it to a file
    df.to_json(json_path, orient='records', force_ascii=False, indent=4)

# 只有当直接运行此文件时才会执行
if __name__ == "__main__":
    excel_path = 'test.xlsx'  # Replace with your Excel file path
    json_path = 'data.json'   # Desired output JSON file path
    excel_to_json(excel_path, json_path)
    print(f'Converted {excel_path} to {json_path}')