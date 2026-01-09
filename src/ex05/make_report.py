from analytics import Research, Analytics
from config import NUM_OF_STEPS, REPORT_TEMPLATE


def main():
    r = Research("data.csv")
    data = r.file_reader()

    analytics = Analytics(data)
    heads, tails = analytics.heads, analytics.tails
    f_heads, f_tails = analytics.fractions()

    predictions = analytics.predict_random(NUM_OF_STEPS)
    forecast_heads = sum(p[0] for p in predictions)
    forecast_tails = sum(p[1] for p in predictions)

    report = REPORT_TEMPLATE.format(
        total=heads + tails,
        heads=heads,
        tails=tails,
        heads_perc=f_heads * 100,
        tails_perc=f_tails * 100,
        steps=NUM_OF_STEPS,
        forecast_heads=forecast_heads,
        forecast_tails=forecast_tails,
    )

    analytics.save_file(report, "report", "txt")
    print(report)


if __name__ == "__main__":
    main()
