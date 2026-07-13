# Recipe recommendation system (RES) but mostly Vietnamese stuff

### Run the program

REMEMBER: This project is kinda old, so use python around 3.10

1. Clone the repo

```
git clone https://github.com/cuongistalented/Vietnamese-Recipe.git
```

2. Install dependency

```
pip install -r requirements.txt
```

3. Run localhost

```
python -m streamlit run app.py

```

### Fine-tuning model

Download dataset and place it to folder `dataset`, follow this structure:

- `images`: Folder contains receipt images
- `train.json`: Train annotation
- `val.json`: Val annotation

Then run this command:

```python
python train.py --output_dir <output_dir> \
                 --max_steps 15000 \
                 --batch_size 4
```
