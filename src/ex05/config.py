NUM_OF_STEPS = 3

REPORT_TEMPLATE = (
    "Report:\n"
    "We made {total} observations tossing a coin: "
    "{tails} were tails and {heads} were heads. "
    "The probabilities are {tails_perc:.2f}% and {heads_perc:.2f}% respectively. "
    "Our forecast is that the next {steps} observations will be: "
    "{forecast_tails} tails and {forecast_heads} heads."
)
