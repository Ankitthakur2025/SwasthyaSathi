# SwasthyaSathi

**A Python and Flask demo that shows how a trained machine learning model turns sample symptom inputs into a dataset label. Built by Ankit.**

[Try the live demo](https://swasthyasathi-nine.vercel.app/) · [How it works](#how-it-works) · [Run locally](#run-locally) · [Project credit and rights](#project-credit-and-rights)

![SwasthyaSathi symptom input form in an earlier version of the Flask app](https://raw.githubusercontent.com/Ankitthakur2025/ankit-thakur-portfolio.dev/a99293ae789e484e49184d0cb45f302a01b38fc7/assets/images/projects/Swasthyasathi.png)

*Earlier version of the symptom input screen. Open the live demo to see the current interface.*

## What I built

I compared five classifiers and integrated the selected linear SVC into a Flask web app so visitors can try the model without running a notebook. The demo accepts a vocabulary of 132 symptom keywords and predicts one of 41 dataset labels. Each label has an educational illustration.

**Stack:** Python · Flask · scikit-learn · pandas

## Try it in one minute

1. Open the [live demo](https://swasthyasathi-nine.vercel.app/) and select **Fill example**.
2. Select **Run model**. The built-in sample returns the **Fungal infection** dataset label.
3. Select **Disease Image** to see the educational illustration for that label.

## How it works

```mermaid
flowchart LR
    A["Sample symptom keywords"] --> B["Validate and encode as 132 binary features"]
    B --> C["Trained linear SVC"]
    C --> D["Dataset label with reference information and illustration"]
```

The Flask app validates comma-separated keywords before building the feature vector. It then matches the model's output to the corresponding CSV reference entries and illustration.

## Run locally

Use Python 3.11 or 3.12. From the repository root:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Open [localhost:5000](http://127.0.0.1:5000/) and choose **Fill example**. Never load a pickle from an untrusted source.

## Scope

This is an academic demo, not a clinically validated tool. Use fictional inputs only. Do not enter personal health information or use the output for diagnosis, medication, or treatment. The experimental chatbot is not included.

## Project credit and rights

© 2026 Ankit, for his original contributions to SwasthyaSathi. This notice does not apply to third-party code, datasets, libraries, or reference photos, which remain subject to their respective terms.
