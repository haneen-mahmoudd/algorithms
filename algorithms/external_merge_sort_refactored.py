import heapq
import os
import tempfile

def process_external_sort(input_filepath, output_filepath, block_limit=1000):
    if block_limit < 1:
        raise ValueError("Block limit must be positive")
    
    created_temp_files = []
    
    try:
        reader = open(input_filepath, "r", encoding="utf-8")
        try:
            has_more = True
            while has_more:
                number_batch = []
                for _ in range(block_limit):
                    line_data = reader.readline()
                    if not line_data:
                        has_more = False
                        break
                    number_batch.append(int(line_data.strip()))
                
                if number_batch:
                    number_batch.sort()
                    tmp_file = tempfile.NamedTemporaryFile(mode="w", delete=False, encoding="utf-8")
                    created_temp_files.append(tmp_file.name)
                    for num in number_batch:
                        tmp_file.write(str(num) + "\n")
                    tmp_file.close()
        finally:
            reader.close()
            
        open_handles = [open(fpath, "r", encoding="utf-8") for fpath in created_temp_files]
        try:
            generator_list = [(int(line) for line in handle) for handle in open_handles]
            sorted_stream = heapq.merge(*generator_list)
            
            writer = open(output_filepath, "w", encoding="utf-8")
            try:
                for sorted_val in sorted_stream:
                    writer.write(f"{sorted_val}\n")
            finally:
                writer.close()
        finally:
            for handle in open_handles:
                handle.close()
    finally:
        for fpath in created_temp_files:
            if os.path.exists(fpath):
                os.remove(fpath)

if __name__ == "__main__":
    if not os.path.exists("input.txt"):
        f_in = open("input.txt", "w", encoding="utf-8")
        for val in [9, 2, 7, 1, 5, 3, 8, 4, 6]:
            f_in.write(f"{val}\n")
        f_in.close()
        
    process_external_sort("input.txt", "sorted.txt", block_limit=3)
    print("Sorted values saved to sorted.txt")
