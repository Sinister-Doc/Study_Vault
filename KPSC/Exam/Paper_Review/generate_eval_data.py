import os, sys, re, json

# Load extracted answers and official keys
with open('Paper_Review/Answer_Sheet/P1_answers.json', encoding='utf-8') as f:
    p1_user_ans = json.load(f)['P1']['answers']
with open('Paper_Review/Answer_Key/P1_key_A.json', encoding='utf-8') as f:
    p1_official_key = json.load(f)['P1']['answers']

with open('Paper_Review/Answer_Sheet/P2_answers.json', encoding='utf-8') as f:
    p2_user_ans = json.load(f)['P2']['answers']
with open('Paper_Review/Answer_Key/P2_key_A.json', encoding='utf-8') as f:
    p2_official_key = json.load(f)['P2']['answers']

print("Loaded keys and user answers")
