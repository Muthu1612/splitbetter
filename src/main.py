from service.data_loader import DataLoader
from service.expense_splitter import ExpenseSplitter
from service.json_writer import JsonWriter
from service.csv_writer import CsvWriter

def main():
    input_file = "input.csv"
    output_file = "output.json"

    all_users = set()

    loader = DataLoader()
    rows = loader.load(input_file, all_users)

    splitter = ExpenseSplitter()
    result = splitter.split(rows, all_users)

    writer = JsonWriter()
    writer.write(result, output_file)

    csv_writer = CsvWriter()
    csv_writer.write(result, "output.csv")

    print(f"Done. Output written to {output_file}")

if __name__ == "__main__":
    main()