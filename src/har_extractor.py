import sys
import json # could use ijson to use generators but would require installing the module
from pathlib import Path
from urllib.parse import urlsplit
import base64



def handle_args():
    try:
        return Path(sys.argv[1])
    except IndexError as e:
        print("No File Argument Specified")
        sys.exit()


def parse_file(file_path):
    with open(file_path, "r", encoding = "utf-8") as input_file:
        entries = json.load(input_file)["log"]["entries"]

    for entry in entries:
        url = urlsplit(entry["request"]["url"]).path
        text = entry["response"]["content"]["text"]
        text_encoding = entry["response"]["content"].get("encoding", "utf-8")

        yield {"url": url, "text": text, "text_encoding": text_encoding}


def main():
    file_path = handle_args()
    file_contents = parse_file(file_path)

    output_path = file_path.parent / "output"
    output_path.mkdir(exist_ok = True)

    for entry in file_contents:
        current_path = output_path / entry["url"].lstrip("/")
        current_path.parent.mkdir(parents = True, exist_ok = True)

        if entry["text_encoding"] == "base64":
            current_path.write_bytes(base64.b64decode(entry["text"]))
        else:
            current_path.write_text(entry["text"].replace("\r", ""), entry["text_encoding"])



if __name__ == "__main__":
    main()
