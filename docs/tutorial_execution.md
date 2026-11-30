# Focused tutorial execution in Colab

After pushing the updated repository, open a fresh Colab runtime. Clone the repository, change into its root and install dependencies once. Run the following cells in order.

```python
!git clone https://github.com/iamhuongthn/ITAI2373-NewsBot-Final.git /content/NewsBotTutorials
%cd /content/NewsBotTutorials
%pip install -q -r requirements.txt nbclient
!python -m spacy download en_core_web_sm
!python scripts/setup_data.py
```

Open each notebook 01 through 07 from GitHub in Colab and run all cells in its own runtime (the existing setup cell handles cloning and dependencies). Download each executed `.ipynb` and replace its matching file in `notebooks/`. Run `NewsBot2_Extension_Evaluation.ipynb` in the same way. Inspect outputs for errors and translation fallback messages before marking complete. Do not overwrite the recorded evaluation evidence with failed runs.

The supplied focused notebooks have no saved execution evidence. This package does not fabricate it. The BBC dataset and pretrained model downloads require network access.
