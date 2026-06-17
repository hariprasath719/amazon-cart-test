import yaml

def load_test_data(file_path):
    with open(file_path, "r") as file:
        file = yaml.safe_load(file)
        return file