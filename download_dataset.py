
import urllib.request
import os

url = "https://huggingface.co/datasets/fancyzhx/ag_news/resolve/main/data/train-00000-of-00001.parquet"

filename = "ag_news_train.parquet"
chunk_size = 64 * 1024  # 64 KB

downloaded = os.path.getsize(filename) if os.path.exists(filename) else 0

while True:
    request = urllib.request.Request(
        url,
        headers={"Range": f"bytes={downloaded}-"}
    )

    with urllib.request.urlopen(request, timeout=120) as response:
        if response.status == 200 and downloaded > 0:
            print("Server does not support resuming. Restarting download.")
            downloaded = 0

        total = int(response.headers.get("Content-Length", 0))
        if response.status == 206:
            total += downloaded

        mode = "ab" if downloaded > 0 else "wb"

        with open(filename, mode) as file:
            while True:
                chunk = response.read(chunk_size)
                if not chunk:
                    break

                file.write(chunk)
                downloaded += len(chunk)

                print(
                    f"\rDownloaded: {downloaded / 1024 / 1024:.2f} MB",
                    end=""
                )

    if total and downloaded >= total:
        break

print("\nDownload complete!")
