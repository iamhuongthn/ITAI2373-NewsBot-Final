# Interactive classroom demonstration

1. Push the updated files to GitHub. Open `notebooks/NewsBot2_Interactive_Demo.ipynb` in Colab using a fresh runtime.
2. Run setup, then launch. Wait for search, NER and summarization warmup. Open the proxy window and keep the runtime connected.
3. Click Find rugby news, Summarize it, then Organizations. Use the same tab for session context. The results are actual inference outputs. Translation is optional and may require another model download.
4. On Slide 06, switch to the browser and return after the demo. Show `evaluation/personalized_brief.json` separately if time allows. The UI does not generate that report.
5. Capture a screenshot after a successful run. Use `demo/recorded_evidence.html` as backup. Do not claim public deployment or successful execution until verified.

If startup fails, inspect the optional log cell. If memory is insufficient, change `NEWSBOT_WARM_SUMMARY` to `0` in the launch cell and demonstrate search and organizations only. A temporary proxy URL expires with the runtime.
