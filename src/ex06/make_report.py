import logging

from analytics import Research, Analytics
from config import (
    NUM_OF_STEPS,
    REPORT_TEMPLATE,
    LOG_FILE,
    TELEGRAM_TOKEN,
    TELEGRAM_CHAT_ID,
    SUCCESS_MESSAGE,
    FAIL_MESSAGE,
)


def main():
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s %(message)s",
    )

    r = Research("data.csv")

    try:
        data = r.file_reader()

        a = Analytics(data)
        f_heads, f_tails = a.fractions()

        predictions = a.predict_random(NUM_OF_STEPS)
        forecast_heads = sum(p[0] for p in predictions)
        forecast_tails = sum(p[1] for p in predictions)

        report = REPORT_TEMPLATE.format(
            total=a.heads + a.tails,
            heads=a.heads,
            tails=a.tails,
            heads_perc=f_heads * 100,
            tails_perc=f_tails * 100,
            steps=NUM_OF_STEPS,
            forecast_heads=forecast_heads,
            forecast_tails=forecast_tails,
        )

        a.save_file(report, "report", "txt")
        print(report)

        
        r.send_to_telegram(TELEGRAM_TOKEN, TELEGRAM_CHAT_ID, SUCCESS_MESSAGE)

    except Exception as e:
        logging.error("Report failed: %s", str(e))

      
        try:
            r.send_to_telegram(TELEGRAM_TOKEN, TELEGRAM_CHAT_ID, FAIL_MESSAGE)
        except Exception as te:
            logging.error("Telegram notify failed: %s", str(te))


if __name__ == "__main__":
    main()
