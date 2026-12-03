# Recipe 06: Shopping assistant grounding

Ground a shopping assistant in your real product data, with Claude, Grok or Gemini. Reach Dog does the grunt work on your catalog: it gathers evidence for every product, plus shopper questions to test an assistant with. You hand those files to your AI model with this prompt. It checks the Reach Dog output against your own products first, then grounds your assistant.

## What you need

- Your catalog as a CSV
- A Reach Dog account, signed in to the developer console: https://platform.reach.dog
- The Shopping assistant grounding recipe in the developer console: https://platform.reach.dog/recipes/06
- The groups from [recipe 01](../01-demand-space-lenses/README.md) (the recipe loads them as input)
- Claude, Grok or Gemini (the chat app is enough)

## Get the Reach Dog files

1. In the developer console, open Recipes and pick shopping assistant grounding. Import your catalog, load the groups from recipe one, and add a few questions your shoppers really ask.
2. Build the request plan. The console shows every request before anything goes out, and nothing is sent until you approve it.
3. Choose Review first API request, approve each request, then download the recipe's files. The [Recipe input files](https://platform.reach.dog/docs/recipe-inputs) page lists the optional files each recipe takes. The files this recipe returns are below; the demo folder has the same files for the demo shop.

The files this recipe gives your model:

- `answer_review.csv`
- `assistant_instructions.txt`
- `product_evidence.jsonl`

## Run the prompt

1. Open a fresh chat in Claude, Grok or Gemini.
2. Attach your catalog CSV and the files above.
3. Paste the prompt from [prompt.md](prompt.md).
4. Check the model's work against your catalog before you publish anything.

Gemini tip: in our runs Gemini sometimes read an uploaded `.csv` as empty. Save the CSV files with a `.txt` extension before you upload them and it reads them reliably.

Optional first step: [audit the Reach Dog output](../../workflows/audit-prompt.md) against your catalog in a fresh chat.

## Try it on the demo

The [demo](demo) folder has a made-up 20-product candle shop (`hearth-and-wick-catalog.csv`) and the real Reach Dog output this recipe returned for it. Attach all of them and paste the prompt to see what you get before you send your own catalog.

## Video walkthroughs

A step-by-step tutorial for each model, with the video, the prompt, the chapters and the full transcript: [Claude](https://reach.dog/developers/tutorials/ground-a-shopping-assistant-in-your-real-product-data-with-claude), [Grok](https://reach.dog/developers/tutorials/ground-a-shopping-assistant-in-your-real-product-data-with-grok), [Gemini](https://reach.dog/developers/tutorials/ground-a-shopping-assistant-in-your-real-product-data-with-gemini).
