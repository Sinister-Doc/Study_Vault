import os, sys, re, json

# 1. PAGE MAPS
p1_page_map = {
    2: [1, 2, 3], 3: [4, 5, 6], 4: [7, 8], 5: [9, 10], 6: [11, 12, 13],
    7: [14, 15], 8: [16, 17], 9: [18, 19, 20], 10: [21, 22], 11: [23, 24],
    12: [25, 26], 13: [27, 28], 14: [29, 30, 31], 15: [32, 33], 16: [34, 35],
    17: [36, 37, 38], 18: [39, 40], 19: [41, 42, 43], 20: [44, 45, 46], 21: [47, 48],
    22: [49, 50, 51], 23: [52, 53], 24: [54, 55, 56], 25: [57, 58], 26: [59, 60],
    27: [61, 62, 63], 28: [64, 65, 66], 29: [67, 68, 69], 30: [70, 71, 72], 31: [73, 74],
    32: [75, 76], 33: [77, 78], 34: [79, 80, 81], 35: [82, 83], 36: [84, 85, 86],
    37: [87, 88, 89, 90], 38: [91, 92], 39: [93, 94], 40: [95, 96], 41: [97, 98, 99],
    42: [100]
}

p2_page_map = {
    2: [1, 2], 3: [3, 4], 4: [5, 6, 7, 8], 5: [9, 10], 6: [11, 12, 13],
    7: [14, 15], 8: [16, 17], 9: [18, 19], 10: [20, 21], 11: [22, 23, 24],
    12: [25, 26, 27], 13: [28, 29, 30], 14: [31, 32], 15: [33, 34], 16: [35, 36, 37],
    17: [38, 39], 18: [40, 41], 19: [42, 43], 20: [44, 45], 21: [46, 47, 48],
    22: [49, 50, 51], 23: [52, 53], 24: [54, 55], 25: [56, 57], 26: [58, 59],
    27: [60, 61, 62], 28: [63, 64, 65], 29: [66, 67, 68, 69], 30: [70, 71, 72],
    31: [73, 74, 75], 32: [76, 77, 78], 33: [79, 80], 34: [81, 82], 35: [83, 84],
    36: [85, 86], 37: [87, 88], 38: [89, 90, 91, 92], 39: [93, 94], 40: [95, 96],
    41: [97, 98, 99], 42: [100]
}

p1_manual_starts = {
    3: {4: 1, 5: 6, 6: 16},
    6: {11: 0, 12: 7, 13: 18},
    9: {18: 1, 19: 9, 20: 17},
    14: {29: 2, 30: 10, 31: 15},
    18: {39: 1, 40: 12},
    21: {47: 0, 48: 11},
    24: {54: 0, 55: 7, 56: 15},
    28: {64: 1, 65: 10, 66: 21},
    30: {70: 0, 71: 7, 72: 15},
    33: {77: 1, 78: 10},
    35: {82: 1, 83: 11},
    41: {97: 2, 98: 11, 99: 18}
}

p2_manual_starts = {
    4: {5: 1, 6: 6, 7: 12, 8: 16},
    12: {25: 0, 26: 6, 27: 13},
    13: {28: 0, 29: 6, 30: 12},
    21: {46: 0, 47: 8, 48: 16},
    26: {58: 0, 59: 13},
    27: {60: 1, 61: 15, 62: 24},
    28: {63: 2, 64: 8, 65: 14},
    29: {66: 1, 67: 7, 68: 11, 69: 17},
    30: {70: 2, 71: 10, 72: 14},
    34: {81: 3, 82: 13},
    36: {85: 0, 86: 13},
    37: {87: 1, 88: 10},
    38: {89: 3, 90: 9, 91: 13, 92: 18}
}

def clean_page(text):
    lines = text.splitlines()
    clean = []
    for l in lines:
        s = l.strip()
        if not s: continue
        if 'SPACE FOR ROUGH' in s or 'ROUGH WORK' in s: continue
        if re.match(r'^\s*67[12]\s+\d+\s*$', s) or re.match(r'^\s*\d+\s+67[12]\s*$', s): continue
        if re.match(r'^[0-9]{7,}$', s): continue
        clean.append(s)
    return clean

def extract_blocks_for_paper(pfx, pmap, manual_starts):
    questions_data = {}
    for p, q_list in pmap.items():
        clean = clean_page(open(f'Paper_Review/padded_ocr/{pfx}/p{p:03d}.txt', encoding='utf-8').read())
        if p in manual_starts:
            starts = manual_starts[p]
        elif len(q_list) == 1:
            starts = {q_list[0]: 0}
        else:
            starts = {q_list[0]: 0}
            cur = 1
            for q_idx in range(1, len(q_list)):
                target_q = q_list[q_idx]
                found = None
                for i in range(cur, len(clean)):
                    l = clean[i]
                    m = re.match(rf'^\s*[^0-9a-zA-Z\(\[\{{\n]{{0,4}}{target_q}[\.\,\:\-\)\s]', l)
                    if m and not l.startswith(f'({target_q})'):
                        found = i; break
                    prev_had_opt = any(re.search(r'[\(\[\{]?[34][\)\]\}]', clean[j]) for j in range(max(0, i-3), i))
                    is_q_start_phrase = bool(re.match(r'^(?:Consider|Identify|Match|Which|What|Who|With reference|In |According|Choose|Arrange|Select|Find|The |Assume|Statements?|List -)\b', l))
                    if prev_had_opt and is_q_start_phrase:
                        found = i; break
                if found is not None:
                    starts[target_q] = found
                    cur = found + 1
                else:
                    starts[target_q] = cur
                    cur += 2
        
        q_sorted = sorted(q_list)
        for idx, q in enumerate(q_sorted):
            s_i = starts[q]
            e_i = starts[q_sorted[idx+1]] if idx + 1 < len(q_sorted) else len(clean)
            block = clean[s_i:e_i]
            questions_data[q] = {'page': p, 'lines': block}
    return questions_data

def split_q_and_opts(lines):
    opt_line_idx = None
    for i in range(len(lines)):
        if re.match(r'^\s*[\(\[\{]?1[\)\]\}][\.\s]', lines[i]):
            opt_line_idx = i
            break
        if re.search(r'[\(\[\{]?1[\)\]\}]', lines[i]) and re.search(r'[\(\[\{]?2[\)\]\}]', lines[i]):
            opt_line_idx = i
            break
            
    if opt_line_idx is None:
        for i in range(len(lines)-1, -1, -1):
            if re.search(r'[\(\[\{]?1[\)\]\}]', lines[i]):
                opt_line_idx = i
                break
                
    if opt_line_idx is not None and opt_line_idx > 0:
        q_lines = lines[:opt_line_idx]
        opt_lines = lines[opt_line_idx:]
    else:
        q_lines = lines[:-2] if len(lines) > 2 else lines
        opt_lines = lines[-2:] if len(lines) > 2 else []
        
    q_text = '\n'.join(q_lines)
    q_text = re.sub(r'^\s*[^0-9a-zA-Z\n]{0,3}\d{1,3}[\.\,\:\-\)\s]\s*', '', q_text).strip()
    
    opt_str = ' '.join(opt_lines)
    opt_str = re.sub(r'[_#@\$\*~]{1,3}', '', opt_str)
    
    pat = re.compile(r'(?:^|\s)(?:[\(\[\{]?([1-4])[\)\]\}][\.\s]*)')
    matches = list(pat.finditer(opt_str))
    opts = {'A': '', 'B': '', 'C': '', 'D': ''}
    num_map = {'1': 'A', '2': 'B', '3': 'C', '4': 'D'}
    for i, m in enumerate(matches):
        num = m.group(1)
        start = m.end()
        end = matches[i+1].start() if i+1 < len(matches) else len(opt_str)
        text = opt_str[start:end].strip()
        opts[num_map[num]] = text
        
    return q_text, opts

print('build_complete_system Part 1 loaded')
