# Benchmarks: results reported on African sign language datasets

This page lists the results reported by each of the **48 dataset papers** included in our systematic mapping (journal and conference papers, 2015–2026).
Values are copied from the papers as reported. They are **not comparable across rows**: each paper uses its own data, split and metric.

What to keep in mind when reading the numbers:

* Most papers evaluate on a random split or with k-fold cross-validation, where the same signer can appear in training and test data. Only four datasets report results on signers held out from training.
* Where both are reported, accuracy drops sharply on unseen signers: 94% → 73% for Ethiopian Sign Language ([Gonfa et al., 2025](https://doi.org/10.1038/s41598-025-19937-0)) and 94% → 66% for Tanzanian Sign Language ([Myagila et al., 2025](https://doi.org/10.3389/frai.2025.1630743)).
* Several papers report validation rather than test accuracy, detection mAP, retrieval scores or model confidence.

NR = not reported; NA = no model results in the paper. Country codes follow ISO 3166-1 alpha-3.

| Dataset | Country | Paper | Metric(s) | Best reported result | Evaluation protocol |
|---|---|---|---|---|---|
| CASL-W60 | CMR | [Lucky et al. (2025)](https://doi.org/10.1016/j.dib.2025.111790) | WER, accuracy (1-WER) | 80.56% validation accuracy (WER 19.44%), 2 layers 8 heads; 69.93% test accuracy (other config) | train/validation/test split |
| ALGSL89 | DZA | [Kheldoun et al. (2023)](https://doi.org/10.33461/uybisbbd.1339892) | accuracy, loss, validation accuracy | Autoencoder 98.99% validation accuracy | train/validation split; signer independence NR |
| Alabib-65 | DZA | [Khellas & Seghir (2023)](https://doi.org/10.1145/3596909) | recognition rate (mean +/- std) | 70.83% recognition rate on unseen signers | signer-independent: 4,484 videos from 29 signers train, 1,754 from 12 signers test, no overlap |
| Algerian medical sign words videos | DZA | [Bellil et al. (2024)](https://doi.org/10.1109/pais62114.2024.10541233) | accuracy, precision, recall, F1 | 100% accuracy (train and test) | NR |
| Algerian SL alphabet and digits images | DZA | [Abderrazak et al. (2024)](https://doi.org/10.1007/978-3-031-82150-9_7) | precision, recall, mAP@0.5 | mAP@0.5 0.9915 (precision 0.9567, recall 0.9717) | NR |
| ESL 11-word video dataset | EGY | [Aly et al. (2021)](https://doi.org/10.1109/niles53778.2021.9600492) | accuracy, F1, log-loss | 64.15% accuracy / 70% F1 (CNN+LSTM) | random 70/30 train/validation split |
| ESL 10-word video dataset | EGY | [Abdelrazik et al. (2023)](https://doi.org/10.23919/fruct58615.2023.10142991) | accuracy, precision, recall, loss | EGRU 94.95% accuracy (precision 94.94, recall 95.06) | 75/25 train/validation |
| ESL gestures-to-audio dataset | EGY | [Ismail et al. (2023)](https://doi.org/10.1109/imsa58542.2023.10217562) | NA | NA (no model results) | NR |
| CESL continuous Egyptian SL sentence dataset | EGY | [Osama et al. (2026)](https://doi.org/10.1109/iicc69623.2026.11582727) | accuracy, precision, recall, F1, WER | MediaPipe-MSTP 94.5% accuracy, F1 97.3%, WER 2.1% | 70/10/20 train/val/test; plus live test with unseen signers |
| Amharic alphabet sign dataset | ETH | [Tamiru et al. (2021)](https://doi.org/10.1007/s00371-021-02099-1) | accuracy | SVM 98.06% average accuracy (ANN 80.82%) | 10-fold cross-validation |
| Amharic sign word/alphabet video dataset | ETH | [Yigzaw et al. (2022)](https://doi.org/10.1155/2022/1112169) | accuracy, precision, F1 | 72.79% accuracy | 80/10/10 train/val/test |
| EthSL alphabet images | ETH | [Abeje et al. (2022)](https://doi.org/10.1007/s11042-022-12768-5) | accuracy | 98.3% test accuracy | train/validation/test partition |
| Derived Amharic alphabet sign dataset | ETH | [Olalekan et al. (2024)](https://doi.org/10.1016/j.heliyon.2024.e38265) | accuracy (10-fold CV) | SVM with normalised HOG+CNN features 97.40% | 10-fold cross-validation |
| CESL-v1 | ETH | [Yehalem et al. (2025)](https://doi.org/10.1109/ict4da67218.2025.11282725) | WER | Bi-LSTM WER 8.82% (signer-independent); unseen-sentence split WER 47% (Bi-GRU) | signer-independent and unseen-sentence splits |
| EthSL skeleton-based sign video dataset | ETH | [Gonfa et al. (2025)](https://doi.org/10.1038/s41598-025-19937-0) | accuracy, F1 (95% CI), p-values; memory/latency | GRU 94% (signer-dependent), 73% (signer-independent) | signer-dependent and signer-independent evaluation |
| Amharic static alphabet images | ETH | [Erkie et al. (2026)](https://doi.org/10.1016/j.engappai.2026.114300) | accuracy (10-fold CV) | SVM with normalised CNN+HOG 98.35% | 10-fold cross-validation |
| Ghanaian Sign Language static alphabet/digit images | GHA | [Odartey et al. (2019)](https://doi.org/10.1145/3357777.3357784) | accuracy, validation loss | 99.1% accuracy, fine-tuned VGG-16, 33 classes (own CNN 96.0%) | 50/25/25 train/val/test split; signer independence NR |
| Ghanaian Sign Language lexicon + webcam query signs | GHA | [Putten (2021)](https://doi.org/10.48550/arXiv.2107.13637) | top-k retrieval accuracy | 90% top-10 accuracy (DTW, with extra participant instances); 95% top-50 (UMAP, dominant arm) | leave-participant query against 1,200-sign lexicon; 8 participants |
| AkwaabaSign | GHA | [Tabari et al. (2026)](https://doi.org/10.69709/caic.2026.130891) | accuracy, precision, recall, F1 | attention LSTM 94.69% test accuracy (F1 92.66%); ConvLSTM 90.28% | NR |
| SignTalk-GSL multiview Ghana healthcare dataset | GHA | [Adetor et al. (2026)](https://doi.org/10.1109/access.2026.3732480) | accuracy, F1, loss | Video Swin Transformer ~90% accuracy (Mamba 85%, CNN 80%, LSTM 78%, RNN 73%) | signer-independent 60,000 / 15,000 train/test |
| SignTalk-Gh | GHA | [Ahene et al. (2026)](https://doi.org/10.1038/s41598-026-43478-9) | WER, sentence accuracy | WER 0.61 (best of three baselines; table text garbled - verify) | NR |
| AfriSign | GHA, NGA, KEN, ZMB, ZWE, ZAF | [Gueuwou et al. (2023)](https://www.semanticscholar.org/paper/65decffc76312f963be4678760d158321b131f5c) | BLEU (SacreBLEU) | low BLEU regime; multilingual model +0.5 BLEU over bilingual average | train/dev/test split per language (Table 2) |
| KSL hand gesture (alphabet) image dataset | KEN | [Nyaga & Wario (2023)](https://doi.org/10.54941/ahfe1003281) | accuracy | >97% prediction accuracy | train 24,000 / test 3,600 images |
| AI4KSL Kenyan Sign Language dataset | KEN | [Wanzare et al. (2023)](https://doi.org/10.52968/15069208) | NA | NA | NR |
| Libyan Sign Language video dataset | LBY | [Alariyibi et al. (2025)](https://doi.org/10.5120/ijca2025925378) | accuracy, precision, recall, F1 | LSTM 84% test accuracy | 60/20/20 train/val/test (best of several splits) |
| MoSL isolated word videos | MAR | [Boukdir et al. (2021)](https://doi.org/10.1007/s13369-021-06167-5) | accuracy, recall, F1, AUROC | 3DCNN 99.00% (+/-0.23) mean accuracy; AUROC 0.986 | 4-fold cross-validation |
| MoSL static sign images | MAR | [Herbaz et al. (2022)](https://doi.org/10.13052/jicts2245-800x.1033) | accuracy | 99.33% accuracy | NR |
| MoSL dataset | MAR | [Fatima et al. (2025)](https://doi.org/10.1016/j.dib.2025.112395) | NA | NA | NR |
| Niger Sign Language (LSNi) isolated sign videos | NER | [Idi et al. (2026)](https://doi.org/10.4236/jcc.2026.149001) | real-time recognition rate | 62.22% (hands only; 56/90 live predictions) | live webcam test: 9 signs x 10 attempts |
| Hausa Sign Language static sign images | NGA | [Hassan et al. (2017)](https://doi.org/10.1109/i2cacis.2017.8239041) | accuracy | 90.5% average accuracy (with PSO) | 70/15/15 train/test/validation (random) |
| Yoruba Sign Language digit images | NGA | [Oyewole et al. (2018)](https://doi.org/10.11648/j.ijics.20180301.12) | PSNR/MSE (filters); recognition accuracy NR | NR | NR |
| Nigerian indigenous sign words image dataset | NGA | [Olabanji et al. (2021)](https://doi.org/10.24018/ejece.2021.5.3.332) | accuracy | 95.28% validation (95.67% training) | 80/10/10 train/val/test |
| Nigerian Sign Language image dataset | NGA | [Kolawole et al. (2022)](https://doi.org/10.24963/ijcai.2022/855) | precision, recall, mAP@0.5, mAP@0.95, accuracy | SSD mAP@0.5 0.9535, mAP@0.95 0.6412 | NR |
| NSL fingerspelling images | NGA | [Oguntimilehin & Balogun (2024)](https://doi.org/10.34028/iajit/21/1/14) | accuracy | 98.85% validation (98.87% training), RGB model | 70/30 train/validation (18,130 / 7,770) |
| NSL 21-word image dataset | NGA | [Okposo et al. (2024)](https://doi.org/10.1109/nigercon62786.2024.10927325) | accuracy | 92% accuracy | 70/30 split (655 test images) |
| NSL English-word sign images | NGA | [O et al. (2025)](https://doi.org/10.33140/ctmc.04.03.02) | confidence score | 72.63% average confidence | NR |
| Kinyarwanda Sign Language 22-gesture videos | RWA | [Semindu & Niyizamwiyitira (2025)](https://doi.org/10.23919/saiee.2025.10755056) | categorical accuracy | about 87% on all 22 signs (final model); 100% only for an earlier 11-sign implementation | NR |
| TunSigns | TUN | [Fakhfakh & Jemaa (2022)](https://doi.org/10.34028/iajit/19/4/10) | correct classification rate, F-score | 98% on TunSigns (also RWTH-Boston 95.83%, SIGNUM 98.21%) | 70/30 train/test |
| TnSL two-handed asymmetrical static signs | TUN | [Daknou et al. (2024)](https://doi.org/10.54455/mcn2702) | accuracy, misclassifications | Xception + Adagrad 98.29% test accuracy (mean of 6 runs) | train/validation/test; 6 repeated runs; balanced sampling |
| TunSL-D | TUN | [Aloui et al. (2024)](https://doi.org/10.1007/978-3-031-81806-6_9) | test accuracy, training time, parameters | TunSLR-25 95.42% test accuracy | 60/20/20 train/val/test |
| TNSL dynamic word videos | TUN | [Askri et al. (2024)](https://doi.org/10.1007/978-3-031-82156-1_3) | accuracy, loss | 98% validation accuracy (K-fold CV) | K-fold cross-validation |
| TuniSL2025 | TUN | [Hamza et al. (2025)](https://doi.org/10.1109/adacis65663.2025.11436399) | NR | NR | NR |
| Tanzania Sign Language 30-word image dataset | TZA | [Myagila & Kilavo (2022)](https://doi.org/10.1080/08839514.2021.2005297) | accuracy, precision, recall; combined 5x2cv F test | CNN 96% overall accuracy (SVM 95.1%); per-fold best CNN 0.985 | 5x2 cross-validation (1:1 splits) |
| Tanzania Sign Language 40-word selfie video dataset | TZA | [Myagila et al. (2025)](https://doi.org/10.3389/frai.2025.1630743) | accuracy | CNN-GRU 94% accuracy; 66% best signer-independent | 8:1:1 split; plus signer-independent tests |
| UWC SASL hand shape-orientation dataset | ZAF | [Jacobs et al. (2016)](https://doi.org/10.1145/2987491.2987524) | accuracy | 70% average accuracy, combined shape+orientation (Table 8) | signer-independent: 5 subjects train, 4 subjects test |
| SASL alphabet smartphone images | ZAF | [Wonder & Mary (2022)](https://doi.org/10.1109/icabcd54961.2022.9856317) | accuracy, log loss | Model 3: 98.77% training, 97.50% prediction accuracy | 85/15 train/validation |
| SASL-English parallel corpus | ZAF | [Setshekgamollo et al. (2023)](https://doi.org/10.1109/africon55910.2023.10293328) | BLEU-1 to BLEU-4; top-1 accuracy (feature models) | 0.51 BLEU-4 (3D-CNN + recurrent); 1.3 BLEU-4 with gloss pre-training | train/dev/test 4139/454/454 segments |
| SASL static alphabet images | ZAF | [Moape et al. (2024)](https://doi.org/10.1109/ictas59620.2024.10507130) | accuracy | 98% average test accuracy | 12,420 train / 4,050 validation images |

Source: [`systematic-mapping/data/extraction_sheet_final.csv`](../systematic-mapping/data/extraction_sheet_final.csv) (columns `metrics`, `best_result`, `evaluation_protocol`).
