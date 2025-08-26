# TH_LDA

This project implements a Latent Dirichlet Allocation (LDA) pipeline to analyze a book dataset and extract relevant topics.

## Project Structure

- **book_dataset.csv**  
  Contains the raw book data used as input.

- **final_preprocessing.py**  
  Preprocesses the raw dataset and generates the processed data file.

- **final_processed_data.csv**  
  The output CSV file containing cleaned and preprocessed data ready for analysis.

- **lda_imp.py**  
  Implements the LDA algorithm to extract topics from the processed data.

- **lda_topics_coherence.txt**  
  Stores the LDA output, including topics and their coherence scores.

- **README.md**

## Setup

1. **Install Dependencies**

   Open the terminal and run:

   ```sh
   pip install -r requirements.txt
   ```

## Results

Topics and coherence

```
Topic 0: 0.012*"business" + 0.011*"microsoft_excel" + 0.009*"monty" + 0.006*"package" + 0.005*"life"
Topic 1: 0.023*"quantum" + 0.010*"machine_learn" + 0.007*"design" + 0.006*"interview" + 0.005*"application"
Topic 2: 0.008*"test" + 0.007*"interview" + 0.005*"simulation" + 0.005*"system" + 0.004*"course"
Topic 3: 0.009*"reptile" + 0.008*"plant" + 0.006*"terrarium" + 0.006*"tank" + 0.004*"vine"
Topic 4: 0.006*"interview" + 0.005*"write" + 0.004*"interactive" + 0.004*"water" + 0.004*"set"
Topic 5: 0.008*"quantitative" + 0.004*"awesome" + 0.004*"management" + 0.004*"biology" + 0.004*"system"
Topic 6: 0.017*"python" + 0.013*"think" + 0.009*"world" + 0.007*"way" + 0.006*"hard"
Topic 7: 0.007*"information" + 0.006*"quick" + 0.006*"excel" + 0.005*"platform" + 0.005*"solution"
Topic 8: 0.011*"algorithm" + 0.007*"developer" + 0.007*"dummy_dummy_computertech" + 0.007*"excel" + 0.006*"example"
Topic 9: 0.009*"graphic" + 0.009*"kid" + 0.008*"python" + 0.007*"script" + 0.007*"boost"
Topic 10: 0.032*"data" + 0.028*"analysis" + 0.020*"statistical" + 0.017*"research" + 0.017*"method"
Topic 11: 0.121*"data" + 0.095*"python" + 0.043*"analysis" + 0.039*"science" + 0.029*"guide"
Topic 12: 0.004*"transformation" + 0.004*"digital" + 0.004*"america" + 0.004*"math" + 0.004*"advance"
Topic 13: 0.008*"design" + 0.007*"datadriven" + 0.007*"first" + 0.005*"system" + 0.005*"clean"
Topic 14: 0.015*"game" + 0.013*"code" + 0.008*"action" + 0.008*"write" + 0.007*"python"
Topic 15: 0.008*"deep_learn" + 0.008*"web" + 0.008*"feature" + 0.008*"hour" + 0.007*"python"
Topic 16: 0.004*"panel" + 0.004*"econometric" + 0.004*"integrate" + 0.004*"topological" + 0.002*"brighter"
Topic 17: 0.010*"engineer" + 0.010*"modern" + 0.007*"pytorch" + 0.006*"deep_learn" + 0.005*"architecture"
Topic 18: 0.015*"excel" + 0.010*"formula" + 0.010*"tutorial" + 0.009*"stepbystep" + 0.009*"master"
Topic 19: 0.006*"network" + 0.004*"lamp" + 0.004*"reptile" + 0.003*"tortoise" + 0.003*"lisinan"
Coherence Score: 0.5303588872366379

```