import argparse
from analytics import compute_summary, fetch_student_scores
from visualizer import render_score_chart


def main():
    parser = argparse.ArgumentParser(description="Fetch student scores and plot performance chart.")
    parser.add_argument("--save", help="Optional PNG file path to export chart instead of opening window")
    args = parser.parse_args()

    records = fetch_student_scores()
    stats = compute_summary(records)

    print(f"Records Fetched : {len(records)}")
    print(f"Average Score   : {stats['average']:.2f}")
    if stats["highest"]:
        print(f"Top Performer   : {stats['highest']['student']} ({stats['highest']['score']})")

    render_score_chart(records, stats["average"], output_path=args.save)


if __name__ == "__main__":
    main()
