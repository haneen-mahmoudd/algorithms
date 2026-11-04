from collections import Counter
import re

def compute_top_frequent(input_text_str, max_limit):
    if max_limit < 1:
        return []
        
    extracted_words = re.findall(r"[a-zA-Z0-9_]+", input_text_str.casefold())
    freq_counter = Counter(extracted_words)
    
    sorted_pairs = sorted(freq_counter.items(), key=lambda p: (-p[1], p[0]))
    return sorted_pairs[:max_limit]

if __name__ == "__main__":
    text_input = input("Enter text: ")
    try:
        limit_val = int(input("How many top words? "))
    except ValueError:
        raise SystemExit("Please enter an integer for k.")
        
    for w_item, f_item in compute_top_frequent(text_input, limit_val):
        print(f"{w_item}: {f_item}")
