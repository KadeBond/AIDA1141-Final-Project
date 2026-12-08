# Retrospective
 
## What I learned
 
- **A score only means something next to simple baselines.** On its own the LSTM looked fine, but it did no better than repeating last month's value.
- **How the evaluation is set up matters as much as the model.** Keeping each battery in a single split and testing on later months stops windows from leaking across months.
- **A straightforward decline curve outperformed the LSTM.**
- **Raw operational records are messy.** They bring missing hours, duplicate entries, and batteries that stop reporting, so every data-cleaning rule needs to be recorded explicitly.
- **Results need checking too.** While reviewing the output tables, two problems turned up after a first set of results had been written up: a wrong base-rate column, and an edge case in the decline curve for rising batteries. The decline-curve code was written with AI help. I fixed both and reran the evaluation before submitting.
 
## A challenge and my response
 
My first LSTM split allowed rows from the same battery to appear in the train, validation, and test sets, which let sequence windows bridge across months and leak information between splits. I changed the split so each battery stays in one set and, with AI help, rebuilt the windows and the test so the model is evaluated on later months. I then compared the LSTM against simple baselines and a decline curve.
 
Because the LSTM still did not improve meaningfully on repeating the last month, I kept it as a tested alternative and chose the decline curve based on the evidence, rather than forcing the more complex model. The decline curve was chosen after seeing the test results, which is a limitation.
 
That taught me that split leakage can make a model look better than it really is, and that clean validation matters more than model complexity.
 
## What I would do differently
 
- Talk with someone who has hands-on field experience earlier, so operational quirks such as shut-ins, restarts, and reporting gaps are understood before writing cleaning rules.
- Link well data to batteries to bring in formation and drilling details.
- Test across more years and time windows.
- Handle rising or recovering batteries as a distinct case, instead of letting a standard decline fit distort them.
 
## What I would do next
 
Add well-level attributes (formation and drilling type), test over more years and time windows, and track how often flagged batteries turn out to be real.
 
