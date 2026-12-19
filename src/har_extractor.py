import sys
import json # could use ijson to use generators but would require installing the module
from pathlib import Path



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
        url = entry["request"]["url"]
        text = entry["response"]["content"]["text"]
        text_encoding = entry["response"]["content"].get("encoding", "utf-8")

        yield {"url": url, "text": text, "text_encoding": text_encoding}


def main():
    file_path = handle_args()
    file_contents = parse_file(file_path)

    print(next(file_contents))



if __name__ == "__main__":
    main()
