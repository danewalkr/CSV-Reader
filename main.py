import pandas as pd
from collections import Counter
import re
import matplotlib.pyplot as plt
from pathlib import Path


def analytic_calculator(csv_file: str):
    """
    Analyze ticket data from a CSV file.

    Metrics:
      - Tickets submitted per day (with chart saved as tickets_trend.png)
      - Average resolution time (in hours)
      - Top 5 most common words in issue descriptions

    Args:
        csv_file (str): Path to the tickets.csv file.

    Returns:
        dict: Dictionary containing all calculated metrics.
    """

    # Load dataset
    try:
        df = pd.read_csv(csv_file)
    except FileNotFoundError:
        raise FileNotFoundError(f"CSV file not found: {csv_file}")

    # Validate required columns
    required_cols = {"issue_description", "resolution_time_hours", "date_submitted"}
    if not required_cols.issubset(df.columns):
        raise ValueError(f"CSV must contain columns: {required_cols}")

    # Text Analysis
    stopwords = {
        'the', 'on', 'is', 'when', 'and', 'a', 'an', 'to', 'of', 'in', 'for', 'with',
        'at', 'by', 'from', 'it', 'this', 'that', 'as', 'are', 'was', 'were', 'be',
        'has', 'have', 'had', 'but', 'or', 'not', 'so', 'if', 'then', 'than', 'which',
        'who', 'whom', 'what', 'where', 'why', 'how'
    }
    all_text = ' '.join(df['issue_description'].astype(str))
    words = [
        word.lower()
        for word in re.findall(r'\b\w+\b', all_text)
        if word.lower() not in stopwords
    ]
    common_words = Counter(words).most_common(5)

    # Numeric Analysis
    average_time = df['resolution_time_hours'].mean()
    tickets_per_day = df['date_submitted'].value_counts().sort_index()

    # Visualization
    plt.figure(figsize=(10, 5))
    tickets_per_day.plot(kind='line', marker='o')
    plt.title('Tickets Submitted Per Day')
    plt.xlabel('Date')
    plt.ylabel('Number of Tickets')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('tickets_trend.png')
    plt.close()

    # Report Output
    report_file = Path("ticket_report.txt")
    with report_file.open('w', encoding="utf-8") as f:
        f.write("Tickets per Day:\n")
        f.write(tickets_per_day.to_string())
        f.write("\n\nAverage Resolution Time (hrs):\n")
        f.write(f"{average_time:.2f}\n")
        f.write("\nTop 5 Common Words:\n")
        for word, count in common_words:
            f.write(f"{word}: {count}\n")

    # Return results for programmatic use
    return {
        "Tickets per day": tickets_per_day,
        "Average Time": average_time,
        "Common Words": common_words,
    }


if __name__ == "__main__":
    results = analytic_calculator("tickets.csv")

    print("\nTickets per Day:\n")
    print(results["Tickets per day"].to_string())

    print("\nAverage Resolution Time (hrs):")
    print(f"{results['Average Time']:.2f}")

    print("\nTop 5 Common Words:\n")
    for word, count in results["Common Words"]:
        print(f"{word}: {count}")