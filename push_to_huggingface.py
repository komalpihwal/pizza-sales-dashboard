

from huggingface_hub import HfApi
import argparse
import os

# ==========================================
# ARGUMENT PARSER
# ==========================================

parser = argparse.ArgumentParser()

parser.add_argument("--processed_data", type=str)

parser.add_argument("--streamlit_files", type=str)

args, unknown = parser.parse_known_args()

# ==========================================
# HUGGING FACE CONFIG
# ==========================================

HF_TOKEN = os.getenv("HF_TOKEN")

REPO_ID = "gjdfkwrfkwril/pizza-analysis"

api = HfApi(token=HF_TOKEN)

# ==========================================
# FILES TO UPLOAD
# ==========================================

files_to_upload = [

    "app.py",

    "requirements.txt"
]

# ==========================================
# UPLOAD FILES
# ==========================================

for file_name in files_to_upload:

    if os.path.exists(file_name):

        api.upload_file(

            path_or_fileobj=file_name,

            path_in_repo=file_name,

            repo_id=REPO_ID,

            repo_type="space"
        )

        print(f"{file_name} uploaded successfully!")

    else:

        print(f"{file_name} not found!")

print("Hugging Face upload completed successfully!")

