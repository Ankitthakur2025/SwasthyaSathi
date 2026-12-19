# SwasthyaSathi

**Python · Flask · scikit-learn · pandas**

An academic prototype that compares five classifiers and integrates a linear SVC into a Flask web app.

## How it works

1. The form validates comma-separated symptom names.
2. The app encodes them as a binary feature vector and passes it to the trained SVC.
3. The UI displays the predicted dataset label with reference information looked up from CSV tables.

## Run locally

Use Python 3.11 or 3.12. From the repository root:

    python -m venv .venv
    # Activate .venv for your operating system.
    python -m pip install -r requirements.txt
    python main.py

Open http://127.0.0.1:5000/. To exercise the form with fictional inputs, enter itching,skin_rash.

## Scope

Not clinically validated. Do not use this demo for diagnosis, medication, or treatment. Use fictional inputs only. The experimental chatbot is not included. Never load a pickle from an untrusted source.

## Project credit and rights

© 2026 Ankit, for his original contributions to SwasthyaSathi. This notice does not apply to third-party code, datasets, libraries, or reference photos, which remain subject to their respective terms.
