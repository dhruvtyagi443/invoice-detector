import glob
import os
import random
from PIL import Image
from huggingface_hub import snapshot_download
from checker import check_invoice

folder = snapshot_download(
    "Francisco-Cruz/InvoicesReceiptsPT",
    repo_type="dataset",
    allow_patterns="1_Images/*",
    local_files_only=True,
)
paths = sorted(glob.glob(os.path.join(folder, "1_Images", "*")))
random.Random(42).shuffle(paths)
paths = paths[:30]

for mode_name, min_score in [("Normal Mode (2/4)", 2), ("Strict 10x Mode (3/4)", 3)]:
    wrong_reject = 0
    wrong_accept = 0

    for path in paths:
        img = Image.open(path)
        w, h = img.size
        cropped = img.crop((0, 0, w, int(h * 0.50)))

        complete_score, _ = check_invoice(img)
        partial_score, _ = check_invoice(cropped)

        if complete_score < min_score:
            wrong_reject += 1
        if partial_score >= min_score:
            wrong_accept += 1

    print(mode_name)
    print("  Complete wrongly rejected:", wrong_reject)
    print("  Partial wrongly accepted: ", wrong_accept)