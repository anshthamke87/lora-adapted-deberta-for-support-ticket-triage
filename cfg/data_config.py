# Data Configuration for Banking77 LoRA Training
# Generated automatically from notebook 01_data_baseline.ipynb

DATASET_NAME = "PolyAI/banking77"
TOTAL_SAMPLES = 13083
NUM_CLASSES = 77
TRAIN_SIZE = 10466
DEV_SIZE = 1308
TEST_SIZE = 1309
RANDOM_SEED = 42
MAX_TEXT_LENGTH = 433
AVG_TEXT_LENGTH = 58.2
AVG_WORD_COUNT = 11.7
CLASS_IMBALANCE_RATIO = 3.03

# Recommended tokenizer settings based on text analysis
RECOMMENDED_MAX_SEQ_LENGTH = 128  # Covers 95th percentile + buffer
