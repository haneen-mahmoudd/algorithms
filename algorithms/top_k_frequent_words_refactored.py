from collections import defaultdict
import re

def extract_frequent_tokens(raw_string, top_count):
    if top_count < 1:
        return []
    
    clean_text = raw_string.lower()
    tokens = re.findall(r"[a-zA-Z0-9_]+", clean_text)
    
    frequency_map = defaultdict(int)
    for token in tokens:
        frequency_map[token] += 1
        
    word_pairs = list(frequency_map.items())
    word_pairs.sort(key=lambda item: (-item[1], item[0]))
    
    return word_pairs[:top_count]

if __name__ == "__main__":
    input_text = input("Enter text: ")
    try:
        limit_k = int(input("How many top words? "))
    except ValueError:
        raise SystemExit("Please enter an integer for k.")
        
    for token_name, count_val in extract_frequent_tokens(input_text, limit_k):
        print(f"{token_name}: {count_val}")
