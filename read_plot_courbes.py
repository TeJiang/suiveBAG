import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import matplotlib.dates as mdates
from datetime import datetime

if __name__ == "__main__":
    # work_path = Path("/Users/tejiang/OneDrive - MNHN/MNHN/2025-10-bag data/Courbes")
    work_path = Path("C:/Users/tjiang/OneDrive - MNHN/MNHN/2025-12-bag data/Courbes")
    file_path = work_path / "Courbes.gdb"
    print(file_path)

    start_date = datetime(2025, 11, 13, 0)  # Year, Month, Day
    end_date = datetime(2025, 11, 13, 23)  # Year, Month, Day
    with open(file_path, "r") as f:
        file = f.readlines()[10:]

    data = []
    for line in file:
        row = line.strip().split("\t")
        data.append(row)

    columns = ["Time", "H2O (ppm)", "O2 (ppm)", "Pressure (Pa)", "Temperature (deg)"]
    df = pd.DataFrame(data, columns=columns)

    # Convert to datetime and numeric
    df["Time"] = pd.to_datetime(df["Time"], format="%d.%m.%Y %H:%M:%S", errors='coerce')
    for col in columns[1:]:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Plotting
    plt.figure(figsize=(26, 12), dpi=300)
    for i, col in enumerate(columns[1:]):  # Skip Time column
        plt.subplot(len(columns) - 1, 1, i + 1)
        plt.plot(df["Time"], df[col])

        # if col in ["H2O", "O2"]:
        #     plt.yscale("log")
        plt.ylabel(col)
        plt.xlim([start_date, end_date])
        if i == 0:
            plt.ylim([0, 20])
        plt.grid(alpha=0.5)

        ax = plt.gca()

        # Set major ticks to every 1 day
        ax.xaxis.set_major_locator(mdates.DayLocator(interval=1))  # Adjust interval if needed
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))  # Format: "Apr 24"

        # Rotate labels for clarity
        plt.xticks(rotation=45)

        # Only show x-axis label on the bottom subplot
        if i != len(columns) - 2:
            plt.tick_params(labelbottom=False)
        else:
            plt.xlabel("Date")

    plt.tight_layout()
    plt.savefig(work_path / "monitor_value_zoom_13_Nov.png", dpi=300)
    plt.close()