# Training Configuration for LoRA DeBERTa
# Use these settings in notebook 02_lora_train.ipynb

# Model settings
MODEL_NAME = "microsoft/deberta-v3-base"
MAX_SEQ_LENGTH = 128  # Based on text length analysis

# LoRA configuration
LORA_R = 8
LORA_ALPHA = 16
LORA_DROPOUT = 0.1
LORA_TARGET_MODULES = ["query_proj", "value_proj"]

# Training hyperparameters
NUM_EPOCHS = 3
BATCH_SIZE = 24  # Adjust based on GPU memory
LEARNING_RATE = 2e-4
WEIGHT_DECAY = 0.01
WARMUP_RATIO = 0.1
FP16 = True  # Enable mixed precision for T4

# Evaluation settings
EVAL_STRATEGY = "epoch"
SAVE_STRATEGY = "epoch"
METRIC_FOR_BEST_MODEL = "eval_f1_macro"
EARLY_STOPPING_PATIENCE = 2

# Target performance (to beat baseline)
BASELINE_MACRO_F1 = 0.8138
TARGET_IMPROVEMENT = 0.03  # +3 points minimum
