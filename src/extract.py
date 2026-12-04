def extract_customers():

    customers = [
        {"id": 101, "name": "Ravi", "city": "Chennai"},
        {"id": 102, "name": "Sindhu", "city": "Bangalore"},
        {"id": 103, "name": "Arun", "city": "Hyderabad"}
    ]

    return customers


if __name__ == "__main__":
    data = extract_customers()

    print(data)