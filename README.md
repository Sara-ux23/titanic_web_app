# titanic_web_app — Anaconda setup

Quick steps to create an Anaconda environment with Python 3.x and run the app.

- Create the conda environment (from project root):

```bash
conda env create -f environment.yml
```

- Activate the environment:

```bash
conda activate titanic_web_app
```

- Install any pip-only requirements (optional):

```bash
pip install -r requirements.txt
```

- Run the app (from project root):

```bash
python app.py
```

If you use VS Code, pick the new conda interpreter named `titanic_web_app`.
