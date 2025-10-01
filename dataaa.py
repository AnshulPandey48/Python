import json
import os
import re
import pandas as pd
import docx
from pypdf import PdfReader

# --- Configuration ---
INPUT_JSON_PATH = r"C:\Users\anshul.pandey\Pictures\structured_data_fixed.JSON"
OUTPUT_JSONL_PATH = "training_data.jsonl"
CHUNK_SIZE = 512  # words per chunk


# --- JSON Loader with Repair ---
def load_and_fix_json(file_path):
    """
    Tries to load a JSON file. If it fails, fallback to line-by-line parsing,
    skipping or fixing broken entries.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        # Clean up common issues
        text = text.replace("\u0000", "")  # remove null chars
        text = re.sub(r"([\{,])\s*'([^']*)'\s*:", r'\1"\2":', text)  # single-quoted keys -> double
        text = re.sub(r",\s*([\}\]])", r"\1", text)  # trailing commas

        try:
            data = json.loads(text)
            print("✅ Successfully loaded full JSON.")
            return data
        except json.JSONDecodeError as e:
            print(f"⚠️ Full JSON parse failed at line {e.lineno}, col {e.colno}. Switching to line-by-line mode.")

        # --- Line-by-line fallback ---
        fixed_data = []
        with open(file_path, "r", encoding="utf-8") as f:
            for i, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue

                try:
                    obj = json.loads(line)
                    fixed_data.append(obj)
                except json.JSONDecodeError:
                    # Try repairing "content" lines that are cut off
                    if '"content":' in line and not line.rstrip().endswith('"'):
                        line = line.rstrip() + '"'  # close string
                        try:
                            obj = json.loads("{" + line + "}")
                            fixed_data.append(obj)
                            continue
                        except:
                            pass
                    print(f"❌ Skipping broken line {i}")

        print(f"✅ Loaded {len(fixed_data)} valid entries from line-by-line parsing.")
        return fixed_data if fixed_data else None

    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None


# --- Text Extraction Functions ---
def extract_text_from_pdf(file_path):
    try:
        reader = PdfReader(file_path)
        return "\n".join([p.extract_text() or "" for p in reader.pages])
    except Exception as e:
        print(f"Error reading PDF {file_path}: {e}")
        return ""


def extract_text_from_docx(file_path):
    try:
        doc = docx.Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs if para.text])
    except Exception as e:
        print(f"Error reading DOCX {file_path}: {e}")
        return ""


def extract_text_from_excel(file_path):
    try:
        xls = pd.ExcelFile(file_path)
        text = ""
        for sheet_name in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name=sheet_name, header=None)
            sheet_text = df.applymap(str).to_string(header=False, index=False)
            text += f"--- Sheet: {sheet_name} ---\n{sheet_text}\n\n"
        return text
    except Exception as e:
        print(f"Error reading Excel file {file_path}: {e}")
        return ""


def get_text_content(file_info):
    if file_info.get("content") and file_info["content"].strip():
        return file_info["content"].strip()

    full_path = file_info.get("full_path")
    file_type = file_info.get("file_type")

    if not full_path or not os.path.exists(full_path):
        print(f"File not found or invalid path: {full_path}. Skipping.")
        return None

    print(f"Extracting text from: {full_path}")
    if file_type == "pdf":
        return extract_text_from_pdf(full_path)
    elif file_type == "docx":
        return extract_text_from_docx(full_path)
    elif file_type in ["xls", "xlsx"]:
        return extract_text_from_excel(full_path)
    else:
        print(f"Unsupported file type: {file_type}. Skipping {full_path}.")
        return None


# --- Main Processing Logic ---
def create_training_data():
    data = load_and_fix_json(INPUT_JSON_PATH)
    if data is None:
        return

    with open(OUTPUT_JSONL_PATH, "w", encoding="utf-8") as f_out:
        total_examples = 0
        for item in data:
            if not isinstance(item, dict):
                continue

            file_name = item.get("file_name", "Unknown Document")
            text = get_text_content(item)

            if not text or not text.strip():
                continue

            words = text.split()
            for i in range(0, len(words), CHUNK_SIZE):
                chunk = " ".join(words[i:i + CHUNK_SIZE])
                if len(chunk.strip()) < 50:  # skip tiny chunks
                    continue

                instruction = (
                    f"Given the following content from the document titled '{file_name}', "
                    "provide a concise summary of this section."
                )
                response = f"This section of the document '{file_name}' contains the following information: {chunk}"

                formatted_entry = {
                    "messages": [
                        {"role": "user", "content": f"{instruction}\n\n---\n\n{chunk}"},
                        {"role": "assistant", "content": response[:1000]}
                    ]
                }

                f_out.write(json.dumps(formatted_entry) + "\n")
                total_examples += 1

    print(f"✅ Successfully created {OUTPUT_JSONL_PATH} with {total_examples} training examples.")


if __name__ == "__main__":
    create_training_data()
