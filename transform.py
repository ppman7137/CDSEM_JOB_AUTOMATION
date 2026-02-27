import csv

INPUT_FILE = "INPUT.csv"
OUTPUT_FILE = "OUTPUT_TEST.csv"

def transform(input_file, output_file):
    # Read all rows
    with open(input_file, newline='') as f:
        reader = csv.reader(f)
        rows = list(reader)

    output_rows = []
    i = 0

    while i < len(rows):
        row = rows[i]

        # Check if this is a @GROUP_S marker
        if row and row[0].strip() == "@GROUP_S":
            output_rows.append(row)  # Add @GROUP_S
            i += 1

            # Collect rows inside the group (until @GROUP_E)
            group_rows = []
            while i < len(rows) and rows[i][0].strip() != "@GROUP_E":
                group_rows.append(rows[i])
                i += 1

            # (3) Add original group rows
            for gr in group_rows:
                output_rows.append(gr)

            # (3) Add copies of group rows with column G (index 6) cleared
            for gr in group_rows:
                new_row = gr[:]
                if len(new_row) > 6:
                    new_row[6] = ""
                output_rows.append(new_row)

            # (4) Copy the 2nd row (index 1), clear col G, set col H to "PITCH-1"
            if len(group_rows) >= 2:
                pitch_row = group_rows[1][:]
                if len(pitch_row) > 6:
                    pitch_row[6] = ""
                if len(pitch_row) > 7:
                    pitch_row[7] = "PITCH-1"
                output_rows.append(pitch_row)

            # Add @GROUP_E (already at rows[i])
            if i < len(rows):
                output_rows.append(rows[i])
                i += 1

        else:
            output_rows.append(row)
            i += 1

    # Renumber column A sequentially (skip marker rows)
    counter = 1
    for row in output_rows:
        if row and row[0].strip() not in ("@GROUP_S", "@GROUP_E", ""):
            row[0] = str(counter)
            counter += 1

    # Write output
    with open(output_file, "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerows(output_rows)

    print(f"Done! Output written to: {output_file}")

if __name__ == "__main__":
    transform(INPUT_FILE, OUTPUT_FILE)
