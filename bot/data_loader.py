import json
import os


class DataLoader:
    def __init__(self):
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        self.base_path = os.getenv("DATA_PATH", os.path.join(base_dir, "data"))
        self.cache = {}

    def load(self, filename):
        if filename in self.cache:
            return self.cache[filename]

        path = os.path.join(self.base_path, filename)

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.cache[filename] = data
                return data
        except FileNotFoundError:
            if filename == "clients.json":
                return {"clientes": []}
            if filename == "products.json":
                return {"produtos": []}
            if filename == "faq.json":
                return {"faq": []}
            return {}
        except Exception as e:
            print(f"Erro ao carregar {filename}: {e}")
            if filename == "clients.json":
                return {"clientes": []}
            if filename == "products.json":
                return {"produtos": []}
            if filename == "faq.json":
                return {"faq": []}
            return {}

    def save(self, filename, data):
        os.makedirs(self.base_path, exist_ok=True)
        path = os.path.join(self.base_path, filename)

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        self.cache[filename] = data

    def get_products(self):
        return self.load("products.json")

    def get_company(self):
        return self.load("company.json")

    def get_faq(self):
        return self.load("faq.json")

    def get_clients(self):
        return self.load("clients.json")

    def save_clients(self, data):
        self.save("clients.json", data)