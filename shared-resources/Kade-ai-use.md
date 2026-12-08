# AI use

## Tool

Claude (Anthropic), used in a chat interface throughout the project.

## What I used it for

- Brainstorming project topics and comparing options (bus transit, oil
  prospectivity, production forecasting).
- Explaining oil and gas terms (battery, formation, horizontal and vertical wells)
  and helping me read the structure of the Petrinex files and choose filters.
- Drafting the scope proposal and the first versions of the repository documents
  in `shared-resources/`.
- Writing code:
  - the first version of the data loader (`load_volumes.py`), which I then edited
    (for example the activity and product constants, dropping columns, and
    dropping rows with blank hours)
  - the evaluation script (`evaluate_methods.py`)
  - the exponential decline-curve forecast (`dca_exp.py`)
  - the window-building and model-wrapper functions inside `train_lstm.py`
- Reviewing my LSTM code and pointing out problems (a split that mixed months, no
  held-out test, blank rates, unscaled inputs).
- Interpreting the evaluation results and drafting the evaluation, decision brief and other
  documents in `shared-resources/`, and drafting the response to the peer review.
- Finding and fixing two bugs in the evaluation (see below).

## What I did myself

- Chose the topic and scope, and the decision to keep the LSTM as a tested
  alternative.
- Downloaded the data and wrote `get_csv.py`.
- Wrote the LSTM model class and training loop in `train_lstm.py`
- Set up the repository, the environment, and `requirements.txt`, and ran all
  scripts on my own machine.

## How I verified it

I ran each script on my own
downloaded data; checked column names against the real file headers; checked row
counts after each cleaning step; read each script; compared
the tables with the figures; checked the NaN count in the model windows. After the fixes I
reran both evaluation settings and checked the regenerated tables against the numbers in the
evaluation document.

## What I changed or rejected

- The AI first described a facility file as a well file and guessed some column
  names. I checked the real file headers and the code uses the real names.
- I questioned whether the transfer columns meant duplicate rows could be
  different parts of one total. That is not verified; the loader keeps the latest
  submission and I note it as an assumption.
- I rejected my own earlier row-based split after it was pointed out that it
  mixed months, and changed to a split by battery ID.

- While checking my results I found that the saved results files had a wrong base-rate and lift
  calculation, and that the decline-curve code (written with AI help) mishandled batteries with a
  rising trend. I fixed both, reran the evaluation, and updated the documents. The conclusion did
  not change.

## Limits of my own checking

The decline-curve forecast and the evaluation script were written with AI help. I
checked that they run and give sensible output on my data.
