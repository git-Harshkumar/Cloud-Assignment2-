import os

class CloudStorage:

    def __init__(self, storage_folder="cloud_storage"):
        self.storage_folder = storage_folder
        os.makedirs(self.storage_folder, exist_ok=True)

    def upload_file(self, local_file, cloud_file):
        with open(local_file, "r") as source:
            data = source.read()

        cloud_path = os.path.join(self.storage_folder, cloud_file)

        with open(cloud_path, "w") as destination:
            destination.write(data)

        print(f"Uploaded {local_file} -> cloud/{cloud_file}")

    def download_file(self, cloud_file, local_file):
        cloud_path = os.path.join(self.storage_folder, cloud_file)

        with open(cloud_path, "r") as source:
            data = source.read()

        with open(local_file, "w") as destination:
            destination.write(data)

        print(f"Downloaded cloud/{cloud_file} -> {local_file}")

    def list_files(self):
        files = os.listdir(self.storage_folder)

        print("Files in cloud storage:")

        for file in files:
            print(file)


storage = CloudStorage()

with open("example.txt", "w") as file:
    file.write("Hello from Cloud Computing!")

storage.upload_file("example.txt", "example.txt")

storage.list_files()

storage.download_file("example.txt", "downloaded.txt")