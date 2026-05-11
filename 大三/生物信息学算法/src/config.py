"""
全局配置文件：路径、参数、常量定义
"""

import os

# --- 路径配置 ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_DIR = os.path.join(BASE_DIR, "InputData")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
CACHE_DIR = os.path.join(OUTPUT_DIR, "cache")
FIGURES_DIR = os.path.join(OUTPUT_DIR, "figures")
RESULTS_DIR = os.path.join(OUTPUT_DIR, "results")
LR_FILE = os.path.join(BASE_DIR, "LigandReceptor_Human.txt")

# --- 癌症类型 ---
CANCER_TYPES = ["LungTumor", "ColonTumor", "BreastTumor"]
CELL_TYPES = ["CancerCell", "TCell"]

# --- 参数 ---
TOP_N_GENES = 1000          # 高变基因数
K_HOP_NEIGHBORS = 5         # 可视化扩展阶数
TOP_K_CENTRALITY = 50       # 中心性分析 Top K
RANDOM_SEED = 42

# --- 确保输出目录存在 ---
for d in [OUTPUT_DIR, CACHE_DIR, FIGURES_DIR, RESULTS_DIR]:
    os.makedirs(d, exist_ok=True)
