# Data

The datasets are **not** in this repository. This page says what each one is, where to get it, and how we split it.

The exact file names of every training, validation and test part are in [`paper/splits/`](paper/splits). They were written by `paper/notebooks/onset_splits_export`, with the same code and random seeds as the paper.

| Dataset | Style | Recordings we use | Training | Validation | Test |
|---|---|---|---|---|---|
| VocalSet + Annotated-VocalSet | vocal exercises | 2,537 | 1,719 | 566 | 252 |
| TONAS | a cappella flamenco | 72 | 48 | – | 24 |
| SVNote1 | short sung melodies | 27 | 18 | – | 9 |
| CSD | children's songs | 109 | 75 | – | 34 |
| ISMIR2014 | public benchmark | 38 | – | – | 38 (no training on it) |

---

## 1. VocalSet + Annotated-VocalSet

**What it is:** 20 professional singers (11 men, 9 women) doing vocal exercises: scales, arpeggios and long notes, with many singing techniques. About 10 hours of audio.

The original VocalSet has no note labels. The labels (where each note starts and ends) come from **Annotated-VocalSet**. It has 4 label versions. We used version 4 ("ext4").

**How we used it:**
- We removed 147 files whose labels did not match the audio (the last label more than 10% away from the end of the audio). That left **2,537 files**. No file of singer male9 passes this check.
- Split by singer, so no singer is in two parts:
  - **test:** female4, male6 (252 files)
  - **validation:** female3, female6, male2, male11 (566 files)
  - **training:** the other 13 singers (1,719 files)
- Our model is trained on the training part only. The validation part is used for early stopping and to choose the peak-picking threshold.
- The same-data test (Experiment 6) uses 48 of the training files; they are listed in `paper/splits/VocalSet_48_same_data.csv`.

**Download:**
- Audio: [VocalSet on Zenodo](https://doi.org/10.5281/zenodo.1193957) (license: CC BY 4.0)
- Labels: [Annotated-VocalSet on Zenodo](https://zenodo.org/records/7061507)

---

## 2. TONAS (a cappella flamenco)

**What it is:** 72 short recordings of **flamenco** singing with no instruments, in 3 styles (Deblas, Martinete 1, Martinete 2). The notes were labelled by hand.

**How we used it:**
- Split by singer, so no singer is in both parts: **48 training** and **24 test** recordings.
- All 72 recordings are also used as a **public benchmark**, as in earlier papers (Section 5.7 of the paper). Models are never trained on TONAS for this benchmark.

**Download:** [TONAS on Zenodo](https://zenodo.org/records/1290722). Access is on request. More info: [TONAS page at MTG-UPF](https://www.upf.edu/web/mtg/tonas).

---

## 3. SVNote1 (short sung melodies)

**What it is:** recordings of three short melodies (butterfly, schoolbell, twinkle) by 9 singers (6 men, 3 women). **Three different people** labelled every recording, which lets us measure how much humans agree with each other. Our copy has 27 of the 30 recordings.

**How we used it:**
- Split by singer: the **test** singers are man3, man5 and woman1 (**9 recordings**); the other 6 singers give **18 training** recordings.
- For training, the label of each note is the mean of the three annotators. For testing, we score against each annotator and report the mean.

**Download:** there is no public download. To get it, please contact [Behnam Faghih](https://www.maynoothuniversity.ie/people/behnam-faghih).

---

## 4. CSD, Children's Song Dataset

**What it is:** 100 children's songs (50 English, 50 Korean), sung by one professional female singer. Each song is recorded in 2 keys, so there are 200 files.

**How we used it:**
- Many of the original Korean labels follow the **sheet music**, not the real singing. So for Korean songs we used a newer, more accurate set of labels (the re-annotation).
- For English songs, we kept only the files whose labels follow the real singing.
- That gives **109 files** (59 English, 50 Korean). Notebook `codes/17_csd-discovery` makes these 109 files from the original download.
- Split by song, separately for each language, so both keys of a song are always on the same side: **75 training** and **34 test** files.

**Download:**
- Audio and original labels: [CSD on Zenodo](https://zenodo.org/record/4785016) (license: CC BY-NC-SA 4.0)
- Re-annotated Korean labels: [CSD re-annotation on GitHub](https://github.com/seyong92/CSD_reannotation)

---

## 5. ISMIR2014 (public benchmark)

**What it is:** the singing-transcription evaluation dataset of Molina et al. (ISMIR 2014): 38 recordings (14 children, 13 men, 11 women) with hand-labelled notes.

**How we used it:** only for testing, as a public benchmark (Section 5.7 of the paper). No model is trained on it. Our scoring code gives the model of Yong et al. 0.931 at ±50 ms here, the same as its paper (0.9305).

**Download:** [Framework for automatic singing transcription: database and software](https://hdl.handle.net/10630/28486) (Universidad de Málaga, released under a CC BY-NC-ND license).

---

## Saved weights

The weights of our 3 main models (`biggerCRNN_ext4_seed0.pt`, `seed1.pt`, `seed2.pt`) are not in this repository. You can make them again by running notebook `codes/12_onset-v2-ext4-biggercrnn-3seeds`, or ask the author.

The published models are downloaded by the notebooks from their authors' pages (see the README).

---

## Folder layout on Kaggle

The notebooks read the data from a private Kaggle dataset. If you want to run them, put your data in the same layout and change the path at the top of each notebook.

```
vocalset-onset/
├── kaggle_upload/kaggle_upload/audio/      VocalSet audio (one folder per singer)
├── annot_ext4_upload/annot_ext4_upload/annot/   Annotated-VocalSet labels, version 4
├── tonas_upload/                           TONAS audio + .notes.Corrected files
├── svnote_upload/
│   ├── audio/
│   └── annot/dooyong | gwangseok | sanghee/     the 3 labellers
├── csd_upload/
│   ├── audio/        the 109 clean files
│   ├── annot/        labels as start,end,pitch
│   └── index.csv
├── (any folder)/     ISMIR2014: <name>.GroundTruth.txt next to an audio/ folder with <name>.wav
└── weights/                                the 3 saved models from notebook 12
```
