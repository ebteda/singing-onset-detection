# Singing Onset Detection Across Singing Styles

This project finds the moments where sung notes begin (**note onsets**), and asks what happens when the **singing style changes**. It was my research internship with **Behnam Faghih** (Maynooth University), during my Data Science master's at **Politecnico di Torino**. It led to a paper (in preparation; the link will be added here).

- **Internship supervisor:** [Behnam Faghih](https://www.maynoothuniversity.ie/people/behnam-faghih) (Maynooth University)
- **Supervisor at Politecnico di Torino:** [Cristina Rottondi](https://www.linkedin.com/in/cristina-rottondi-b727042a2)

---

## About this project

The internship started with one simple goal: **build a deep learning model that finds note onsets in singing**. The model worked well on vocal exercises. But when we tested it on other kinds of singing, its score dropped a lot. So the project turned into a question: **why do onset detectors drop on a new singing style, and how can we fix it?**

---

## The idea in short

1. We trained a small neural network (a **CRNN**) to find onsets in **vocal exercises** (VocalSet).
2. We tested it, and **three published models** trained on songs, on other styles: **a cappella flamenco** (TONAS), **short sung melodies** (SVNote1) and **children's songs** (CSD).
3. Every model dropped on a style it had not learned. We split the drop into two parts: a **timing habit** of the labels, and the **style itself**.
4. Then we tried to fix it with **a few labelled songs** of the new style.

**Main finding:** for singing onset detection, the **style of the training data matters more than the model**. A few labelled songs of a new style, mixed with some of the old recordings, are a cheap fix.

---

## The model

- **Input:** the audio (mono, 44.1 kHz), turned into a **log-mel spectrogram** inside the model (10 ms frames, 128 mel bands).
- **Network:** 3 convolutional blocks, then a 3-layer **bidirectional GRU**, which looks at what comes before and after each moment. About **3.9 M parameters**.
- **Output:** for every 10 ms, the chance that a note starts there. **Peak picking** turns these chances into onset times.
- **Training:** vocal exercises only (VocalSet, 1,719 recordings), three times with different random seeds. All results are the mean of the three.

**Score:** **onset F1** (higher is better, 1.0 is perfect), computed with [mir_eval](https://github.com/craffel/mir_eval). A detected onset counts as correct if it is within a **tolerance window** of a labelled onset. The standard window is **±50 ms**; we also report ±20, ±100 and ±150 ms.

---

## Main results

**Four models, four styles, no training on the test style** (onset F1 at ±50 ms):

| Model | Trained on | VocalSet | TONAS | SVNote1 | CSD |
|---|---|---|---|---|---|
| Our model | vocal exercises | **0.919** | 0.416 | 0.645 | 0.758 |
| Yong et al. (2023) | songs | 0.550 | 0.491 | **0.916** | 0.816 |
| ROSVOT (2024) | songs | 0.515 | 0.466 | 0.104 | 0.357 |
| YourMT3+ (2024) | songs | 0.502 | **0.500** | 0.771 | **0.841** |

![Onset F1 as the tolerance window grows](images/f1_by_window.png)

**Extra training on 3 songs of the new style** (onset F1 at ±50 ms, before → after):

| Model | TONAS | SVNote1 | CSD |
|---|---|---|---|
| Our model | 0.416 → **0.701** | 0.645 → **0.955** | 0.758 → **0.801** |
| Yong et al. (2023) | 0.491 → **0.668** | 0.916 → **0.967** | 0.816 → **0.864** |

**What we learned:**

- **The drop goes both ways.** Our model is the best on vocal exercises but falls to 0.42 on TONAS. The published models, trained on songs, score only 0.50–0.55 on vocal exercises.
- **Part of the drop is a timing habit.** A sung note often has no sharp start, so each dataset marks it at a slightly different moment, and each model learns the habit of its own labels. On SVNote1, all four models place their onsets 18 to 86 ms early. Just moving them by one fixed time lifts ROSVOT from 0.10 to 0.65.
- **The rest comes from the style itself.** Without training on TONAS, no model goes above 0.71 on it, even with a ±150 ms window.
- **A few songs fix most of it.** One to three labelled songs of the new style recover most of the drop, for both models we tested.
- **But the model forgets.** After 3 TONAS songs, our model falls from 0.92 to 0.50 on vocal exercises. Mixing some old VocalSet recordings into the extra training keeps it at 0.88.
- **A bigger model does not help.** Trained on the same data, the model of Yong et al., six times bigger than ours, is not clearly better.
- **Changing the input does not help either.** Other inputs (spectrogram, MFCC, raw audio) do not remove the drop.

---

## The notebooks

The notebooks behind the paper are in `paper/notebooks`, in the order of the paper. Each one is complete on its own.

| # | Notebook | What it does | In the paper |
|---|---|---|---|
| 0 | onset_splits_export | Writes the file lists of every training, validation and test part | Table 1 |
| 1 | onset_V9_training_data | The same model, trained on each style, on all together, and with one style left out | Experiment 1 |
| 2 | onset_V10_input_type | Other inputs: spectrogram, MFCC, raw audio | Experiment 2 |
| 3 | onset_V4_V2_audio_settings | Other audio settings: sample rate, FFT size, frame step, number of mel bands and MFCCs | Experiment 2 |
| 4 | onset_V8_final_run | **The final run:** the published models, extra training on 3 songs and on all songs, the same-data test, the public benchmarks, how much the annotators agree | Experiments 3, 5, 6 and the benchmarks |
| 5 | onset_V5_timing_and_learning_curve | The timing habit of every model, one time shift, and extra training on 1 to 10 songs | Experiments 4 and 5 |
| 6 | onset_V11_forgetting | Forgetting, with and without mixing in old recordings | Experiment 5 |

**Other folders:**

- `paper/splits`: the file names of every part, so the same splits can be used again.
- `paper/results`: the scores as small tables (CSV).
- `paper/predictions`: for every test recording, the times where each model said "a note starts here". With them, anyone can check our scores, or score the models another way, without running them (the published models need hours of GPU time).
- `paper/figures/make_figures.py`: draws the plot above.
- `codes`: notebooks 00–22, how the model was built, in the order we made them (see "Good to know").

---

## Folders

```
singing-onset-detection/
├── README.md, DATA.md, LICENSE, requirements.txt
├── images/                 the plot used in this README
├── paper/
│   ├── notebooks/          the 7 notebooks behind the paper (as they ran, with outputs)
│   ├── splits/             training, validation and test file lists (CSV)
│   ├── results/            the scores (CSV)
│   ├── predictions/        the predicted onset times of every model (JSON, zipped)
│   └── figures/            make_figures.py
└── codes/                  notebooks 00–22: building the model
```

---

## How to run

- The notebooks were made for **Kaggle**, with a **T4 GPU** (the splits notebook needs no GPU).
- They read the data from my private Kaggle dataset. To run them, put your data in the same folder layout and change the path at the top of each notebook. See [DATA.md](DATA.md).
- Most notebooks need the 3 saved versions of our model. Notebook `codes/12_onset-v2-ext4-biggercrnn-3seeds` makes them.
- The published models are downloaded by the notebooks themselves, so **Internet must be on**.
- Main libraries: PyTorch, torchaudio, librosa, mir_eval. See [requirements.txt](requirements.txt).

The datasets are **not** in this repository. See [DATA.md](DATA.md) for what they are and where to get them.

---

## Good to know

- **Notebooks 00–22 use an older scoring code**, so their numbers are a little different from the paper (for example, our model on TONAS: 0.430 there, 0.416 in the paper). For every number in the paper, use the `paper` folder.
- **Some test sets are small** (9 recordings for SVNote1, 24 for TONAS). With other songs, the numbers could move by a few points.
- **The extra training of Yong et al.'s model used our own training loop**, not the recipe of its authors.
- **The same-data test (Experiment 6) was run once**, with one random seed.
- **The V11 notebook is a public copy.** The run also had a first part with a rule-based method that is not used in the paper. That part was removed; the forgetting part is unchanged.
- The notebooks are uploaded **as they were run**, with their outputs.

---

## License

The code is under the [MIT License](LICENSE). The datasets are not mine and keep their own licenses (see [DATA.md](DATA.md)); for example, CSD may be used for non-commercial purposes only.
