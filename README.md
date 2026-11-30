# Singing Onset Detection Across Singing Styles

This repository has the code, the data splits, the results and the predictions behind our paper on **singing onset detection across singing styles**. A note onset is the moment a sung note begins.

**Paper:** in preparation (the link will be added here).

- **Internship supervisor:** [Behnam Faghih](https://www.maynoothuniversity.ie/people/behnam-faghih) (Maynooth University)
- **Supervisor at Politecnico di Torino:** [Cristina Rottondi](https://www.linkedin.com/in/cristina-rottondi-b727042a2)

---

## The idea in short

Onset detectors are usually trained and tested on one singing style. We asked what happens to our model, and to three published models, when the style changes: how much the score drops, what the drop is made of, and how to recover it.

1. **The drop goes both ways.** Our model, trained on vocal exercises (VocalSet), scores 0.92 on singers it has never heard, but only 0.42 on TONAS. Three published models, trained on songs, score only 0.50–0.55 on VocalSet.
2. **Part of the drop is a timing habit.** A sung note often has no sharp start, so each dataset marks it at a slightly different moment, and each model learns the habit of its own training labels. On SVNote1, all four models place their onsets 18 to 86 ms early. One time shift lifts ROSVOT on SVNote1 from 0.10 to 0.65.
3. **The rest comes from the style itself.** Without training on TONAS, no model goes above 0.71 on it, even with a ±150 ms tolerance.
4. **A few songs fix most of it.** Extra training on one to three labelled songs of the new style lifts our model from 0.42 to 0.70 on TONAS and from 0.65 to 0.96 on SVNote1. The model of Yong et al. behaves the same way (TONAS 0.49 to 0.67).
5. **Forgetting, and how to avoid it.** Extra training on songs alone makes our model worse on vocal exercises (VocalSet 0.92 to 0.50 after three TONAS songs). Mixing some VocalSet recordings into the extra training keeps VocalSet at 0.88.
6. **A bigger model brings no clear gain.** Trained on the same data, the model of Yong et al., six times bigger than ours, is not clearly better.

**Main message:** for singing onset detection, the style of the training data matters more than the model.

All numbers are onset F1 at ±50 ms unless stated otherwise.

---

## Our model

- **Input:** the audio (mono, 44.1 kHz), turned into a log-mel spectrogram inside the model (2048-point FFT, 10 ms hop, 128 mel bands).
- **Network:** a CRNN: three convolutional blocks (32, 64 and 128 filters), then a 3-layer bidirectional GRU (128 units each way). About 3.9 M parameters.
- **Outputs:** for every 10 ms frame, an onset probability, an offset probability and a note state (sound or rest). Only the onset output is used at test time; the other two help during training.
- **From probabilities to onsets:** peak picking (probability at least 0.8, a local maximum, at least 30 ms after the previous onset).
- **Training:** VocalSet only (1,719 recordings), three random seeds. All results are the mean of the three.

## Scoring

- **Onset F1** with [mir_eval](https://github.com/craffel/mir_eval), all notes of a test set pooled together.
- Four tolerance windows: **±20, ±50, ±100 and ±150 ms**. ±50 ms is the standard one.
- **SVNote1** has three annotators. We score against each of them and report the mean.

---

## What is in this repository

```
README.md, DATA.md, LICENSE, requirements.txt
paper/                         everything behind the paper
├── notebooks/                 the notebooks that produced the paper's numbers (as they ran, with outputs)
├── splits/                    the file names of every training, validation and test part
├── results/                   the result tables (CSV)
├── predictions/               the onset times predicted by every model in the final run (JSON, zipped)
└── figures/make_figures.py    draws Figure 3 of the paper
codes/                         notebooks 00–22: how the model was built (development history)
```

## Reproduce the paper

| In the paper | Notebook (`paper/notebooks/`) | Result file |
|---|---|---|
| Table 1, data splits | `onset_splits_export` | `paper/splits/*.csv` |
| Section 3.4, how much the annotators agree | `onset_V8_final_run` | `paper/results/V8_human_agreement.csv` |
| Table 3, training data (Experiment 1) | `onset_V9_training_data` (first row from V8) | printed in the notebook |
| Table 4 (a), input type (Experiment 2) | `onset_V10_input_type` (mel row from V8) | printed in the notebook, `paper/predictions/V10_predictions.zip` |
| Table 4 (b), audio settings (Experiment 2) | `onset_V4_V2_audio_settings` | `paper/results/V4_V2_settings_results.csv` |
| Table 5, published models (Experiment 3), and Figure 3 | `onset_V8_final_run` | `paper/results/V8_results.csv`, `paper/predictions/V8_predictions.zip` |
| Table 6, timing habit and one time shift (Experiment 4) | `onset_V5_timing_and_learning_curve` (cells 10–11) | printed in the notebook |
| Table 7, a few songs (Experiment 5) | `onset_V5_timing_and_learning_curve` (cell 12) for 1–10 songs; `onset_V8_final_run` for 0 and all songs | printed in the notebook, `paper/results/V8_results.csv` |
| Table 8, forgetting (Experiment 5) | `onset_V11_forgetting` | `paper/results/V11_forgetting_results.csv` |
| Table 9, same data (Experiment 6) | `onset_V8_final_run` (it trains the model of Yong et al.; our model was trained earlier, in V6, and is only scored here) | `paper/results/V8_results.csv` |
| Table 10, public benchmarks (Section 5.7) | `onset_V8_final_run` | `paper/results/V8_results.csv` |

**About the V11 notebook:** the run also had a first part with a rule-based method that is not used in the paper. That part is removed from this public copy; the forgetting part is unchanged.

### The published models we tested

All three are run with their authors' code and released weights, and we keep only the note onsets. The exact versions are in `onset_V8_final_run`.

| Model | Code and weights |
|---|---|
| Yong et al. (2023) | [phoneme-informed-note-level-singing-transcription](https://github.com/seyong92/phoneme-informed-note-level-singing-transcription), release 0.1.0 |
| ROSVOT (Li et al., 2024) | [ROSVOT](https://github.com/RickyL-2000/ROSVOT), checkpoints from the link in its README |
| YourMT3+ (Chang et al., 2024) | [mt3-infer](https://github.com/openmirlab/mt3-infer) at commit `d8cbd28`, checkpoint `YPTF.MoE+Multi (noPS)` from the [YourMT3 Hugging Face space](https://huggingface.co/spaces/mimbres/YourMT3) |

### Predictions

Each JSON file in the zips has the predicted onset times (in seconds) for every test file: `{dataset: {file: [onsets]}}`. With them, any score or tolerance window can be computed again without running a model.

---

## How to run

- The notebooks were made for **Kaggle**, with a **T4 GPU** (the splits notebook needs no GPU).
- They read the data from a private Kaggle dataset: `/kaggle/input/datasets/alirahmatpour/vocalset-onset`. To run them, put the data in the same folder layout (see [DATA.md](DATA.md)) and change that path.
- Most paper notebooks need the 3 saved models of our CRNN (`biggerCRNN_ext4_seed0.pt`, `seed1.pt`, `seed2.pt`). They are made by notebook `codes/12_onset-v2-ext4-biggercrnn-3seeds`.
- The published models are downloaded by the notebooks themselves, so Internet must be on.
- Main libraries: see [requirements.txt](requirements.txt).

The data and the saved weights are **not** in this repository. See [DATA.md](DATA.md) for the datasets and where to get them.

---

## Development history (`codes/`, notebooks 00–22)

These are the notebooks we used to build the model, in the order we made them, uploaded as they were run.

- They use an **older scoring code** (frame-based matching), so their numbers are a little different from the paper. For example, our model on TONAS: 0.430 there, 0.416 in the paper.
- **Part 1 (00–12)** builds the model on VocalSet: label versions, bigger models, LSTM and attention, data augmentation. Notebook **12** trains the final model three times and saves the weights that all later notebooks use.
- **Part 2 (13–20)** first tests on other singing styles, extra training on a few songs, and training on all datasets together.
- **Part 3 (21–22)** first tests of other input types.

For every number in the paper, use the `paper/` folder.

---

## License

The code is under the MIT License, see [LICENSE](LICENSE). The datasets keep their own licenses (see [DATA.md](DATA.md)); for example, CSD may be used for non-commercial purposes only.
