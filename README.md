# Hall Ticket Verification

A Flask web app that checks whether an exam hall ticket is genuine. It matches the face on the
ticket against known students with face recognition (MTCNN + FaceNet from `facenet-pytorch`),
reads the ticket text with Tesseract OCR, and compares the details with a SQLite database.

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | The web app (login page, ticket upload, verification) |
| `train.py` | Builds the face data from the photos in `pic/` and saves `data1.pt`, `data2.pt`, `data3.pt` |
| `create.py` / `insert.py` | Create the `student.sqlite` table and add the sample students |
| `test.py` / `main.py` | Command-line face match tests |
| `templates/`, `static/` | HTML pages, CSS and images |
| `pic/<NAME>/` | One folder of photos per student; the folder name is the student's name |

## Setup

1. Install [Tesseract OCR for Windows](https://github.com/UB-Mannheim/tesseract/wiki) to the default
   folder `C:\Program Files\Tesseract-OCR`.
2. Create a Python 3.10 environment and install the libraries:

   ```
   conda create -n hallticket python=3.10 -y
   conda activate hallticket
   pip install torch==2.2.2 torchvision==0.17.2 "numpy<2" facenet-pytorch==2.5.3 flask opencv-python pytesseract pillow
   ```

3. Build the face model files. `data3.pt` is over GitHub's file size limit, so it isn't in this
   repository. Run this once from the project folder:

   ```
   python train.py
   ```

## Run

```
python app.py
```

Open http://127.0.0.1:5000, log in (for example `alice` / `password123`, set in `app.py`) and
upload a hall ticket image.

## Adding students

1. Add a folder `pic/<NAME>/` with a clear photo of the student.
2. Add the student's row to `student.sqlite` (see `insert.py`).
3. Run `python train.py` again.
