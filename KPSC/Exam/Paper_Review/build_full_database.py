import os, sys, re, json

# 1. LOAD EXTRACTED ANSWERS AND OFFICIAL KEYS
with open('Paper_Review/Answer_Sheet/P1_answers.json', encoding='utf-8') as f:
    p1_user_raw = json.load(f)['P1']['answers']
with open('Paper_Review/Answer_Key/P1_key_A.json', encoding='utf-8') as f:
    p1_key_raw = json.load(f)['P1']['answers']

with open('Paper_Review/Answer_Sheet/P2_answers.json', encoding='utf-8') as f:
    p2_user_raw = json.load(f)['P2']['answers']
with open('Paper_Review/Answer_Key/P2_key_A.json', encoding='utf-8') as f:
    p2_key_raw = json.load(f)['P2']['answers']

# Extract blocks from build_complete_system
from build_complete_system import extract_blocks_for_paper, split_q_and_opts, p1_page_map, p2_page_map, p1_manual_starts, p2_manual_starts

p1_blocks = extract_blocks_for_paper('p1', p1_page_map, p1_manual_starts)
p2_blocks = extract_blocks_for_paper('p2', p2_page_map, p2_manual_starts)

print(f"Extracted {len(p1_blocks)} questions for P1 and {len(p2_blocks)} for P2.")
