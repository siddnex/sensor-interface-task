import csv

SENSORS = {"voltage": "V", "current": "A", "temperature": "C"}
STATUSES = {"open", "pending", "closed"}


def check_file(filename, prefix):
    lines = [f"=== {filename} ==="]

    with open(filename, "r", encoding="utf-8") as f:
        rows = csv.DictReader(f)

        for row_num, row in enumerate(rows, start=2):
            sample_id = row["sample_id"].strip()
            ts = row["timestamp"].strip()
            sensor = row["sensor"].strip()
            status = row["status"].strip()

            errors = []
            if not sample_id.startswith(prefix):
                errors.append("bad_id")
            if not (len(ts) == 20 and ts.endswith("Z") and "T" in ts):
                errors.append("bad_timestamp")
            if sensor not in SENSORS:
                errors.append("bad_sensor")
            if status not in STATUSES:
                errors.append("bad_status")

            try:
                value = float(row["value"])
                threshold = float(row["threshold"])
            except ValueError:
                errors.append("bad_number")
                value = threshold = None

            if errors:
                lines.append(f"Row {row_num} ({sample_id}): REJECTED -> {', '.join(errors)}")
            else:
                unit = SENSORS[sensor]
                over = value > threshold
                lines.append(
                    f"Row {row_num} ({sample_id}): PASS | {sensor}={value}{unit} | threshold={threshold}{unit} | over={over}"
                )

    return lines


output = []
output.extend(check_file("practice-data.csv", "SAMPLE-"))
output.extend(check_file("synthetic-data.csv", "SYNTH-"))

report = "\n".join(output) + "\n"
print(report)

with open("validation_output.txt", "w", encoding="utf-8") as f:
    f.write(report)