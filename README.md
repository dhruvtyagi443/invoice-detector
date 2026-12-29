# Invoice Completeness Checker

Detects partial invoices using **OpenCV** + **RapidOCR** + **LogisticRegression** in a simple **Streamlit** app, including Finance's 10x cost-sensitive threshold.

## Run Locally
```bash
pip install -r requirements.txt
python train.py
streamlit run app.py
```

## Deploy on Render
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`