from pathlib import Path

def check_bar_code(barcode):
    window = 1
    pattern = ''

    while window <= len(barcode):
        pattern = list(barcode[0 : window])

        len_pattern = len(pattern)
        
        start_idx = len_pattern
        end_idx = min(len_pattern + window, len(barcode))

        repetion = True
        while end_idx <= len(barcode):
            other_pattern = list(barcode[start_idx: end_idx])
            if len(other_pattern) == 0:
                break
           
            for i,c in enumerate(other_pattern):
                if pattern[i % len(pattern)] == other_pattern[i]:
                    continue
                elif pattern[i % len(pattern)] == '?' and other_pattern[i] == '?':
                    continue
                elif pattern[i % len(pattern)] == '?' and other_pattern[i] != '?':
                    pattern[i % len(pattern)] = other_pattern[i]
                    continue
                elif pattern[i % len(pattern)] != '?' and other_pattern[i] == '?':
                    continue
                else:
                    repetion = False
                    break

            if not repetion:
                break

            previous_end_idx = end_idx
            start_idx = end_idx
            end_idx = min(previous_end_idx + len_pattern, len(barcode))
           
        if repetion:
            break

        window += 1

    return len(pattern)

program = Path("Day4_input.txt").read_text(encoding="utf-8").strip().splitlines()

total_number_instructions = 0
for p in program:
    total_number_instructions += check_bar_code(p)

print(total_number_instructions)
