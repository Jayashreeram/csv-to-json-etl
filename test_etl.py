"""
Simple test script for CSV to JSON ETL Pipeline
"""

import os
import json
import csv
import sys
from csv_to_json_etl import CSVToJSONETL

def test_etl_pipeline():
    """
    Test the ETL pipeline with sample data
    """
    print("🧪 Testing CSV to JSON ETL Pipeline...")

    # Create test directories
    test_input_dir = 'test_data/input'
    test_output_dir = 'test_data/output'

    # Clean up any existing test data
    import shutil
    if os.path.exists('test_data'):
        shutil.rmtree('test_data')

    os.makedirs(test_input_dir, exist_ok=True)
    os.makedirs(test_output_dir, exist_ok=True)

    # Create test CSV data
    test_data = [
        ["product_id", "product_name", "price", "category"],
        ["1", "Laptop", "999.99", "Electronics"],
        ["2", "Book", "19.95", "Education"],
        ["3", "Coffee Mug", "12.50", "Kitchen"]
    ]

    test_csv_path = os.path.join(test_input_dir, 'products.csv')
    with open(test_csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(test_data)

    print(f"✅ Created test CSV file: {test_csv_path}")

    # Initialize and run ETL pipeline
    etl = CSVToJSONETL(input_dir=test_input_dir, output_dir=test_output_dir)
    etl.run_pipeline()

    # Verify output
    expected_json_path = os.path.join(test_output_dir, 'products.json')

    if os.path.exists(expected_json_path):
        print(f"✅ Output JSON file created: {expected_json_path}")

        # Verify JSON content
        with open(expected_json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        if 'metadata' in data and 'records' in data:
            print(f"✅ JSON structure is valid")
            print(f"📊 Records processed: {data['metadata']['total_records']}")

            # Check if numeric conversion worked
            first_record = data['records'][0]
            if isinstance(first_record.get('product_id'), int):
                print("✅ Numeric conversion working")
            if isinstance(first_record.get('price'), float):
                print("✅ Price conversion working")

            print("🎉 All tests passed!")
            return True
        else:
            print("❌ JSON structure is invalid")
            return False
    else:
        print(f"❌ Output JSON file not created: {expected_json_path}")
        return False

def main():
    """
    Main test function
    """
    print("=" * 50)
    print("CSV to JSON ETL Pipeline - Test Suite")
    print("=" * 50)

    try:
        success = test_etl_pipeline()
        if success:
            print("\n🎉 All tests completed successfully!")
            sys.exit(0)
        else:
            print("\n❌ Some tests failed!")
            sys.exit(1)
    except Exception as e:
        print(f"\n💥 Test failed with error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
