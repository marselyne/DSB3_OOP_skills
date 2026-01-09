
NUM_OF_STEPS = 3

REPORT_TEMPLATE = (
    "Report:\n"
    "We made {total} observations tossing a coin: "
    "{tails} were tails and {heads} were heads. "
    "The probabilities are {tails_perc:.2f}% and {heads_perc:.2f}% respectively. "
    "Our forecast is that the next {steps} observations will be: "
    "{forecast_tails} tails and {forecast_heads} heads."
)

LOG_FILE = "analytics.log"

TELEGRAM_TOKEN = "8535915194:AAENrvAg-k-Gwh_IYXo1fN46dGj0FtKk5Mw"
TELEGRAM_CHAT_ID = "1372614307"

SUCCESS_MESSAGE = "Отчет успешно создан"
FAIL_MESSAGE = "Отчет не был создан из-за ошибки"
