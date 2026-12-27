# RAG-Based AI Teaching Assistant

Ask a question about recorded lectures and get an answer based on the lecture transcripts, with timestamps that show where to watch.

## How it works

1. FFmpeg extracts audio from each lecture video.
2. Whisper (large-v2) transcribes and translates the Hindi audio into English with timestamps.
3. Transcript segments are merged into chunks of about 60 seconds with about 15 seconds of overlap.
4. BGE-M3 (through Ollama) creates an embedding for each chunk.
5. A question is embedded and compared with all chunks using cosine similarity.
6. The best matching chunks and their neighbours are given to Llama 3.2 1B, which writes the answer.
7. The Streamlit app shows the answer and buttons that play the video from the matching time.

## Setup

Requires Python 3.9+, [Ollama](https://ollama.com), and FFmpeg (only for processing new videos).

```
pip install -r requirements.txt
ollama pull bge-m3
ollama pull llama3.2:1b
python merge_chunks.py
python preprocessed_json.py
python -m streamlit run app.py
```

The transcripts are included in `jsons/`. To play video from the app, place the lecture videos in `rag_sample-videos/` with `#<lecture number>` in each file name. Videos are not included in this repository.

To process your own lectures, put the videos in `rag_sample-videos/`, then run `python video_to_mp3.py` and `python mp3_to_json.py` before the commands above.

For a terminal version, run `python process_incoming.py`.

## Retrieval evaluation

`python evaluate.py` runs 14 questions, each labelled with the lecture and time range that answers it.

| Metric | 5-segment chunks | 60-second chunks with overlap |
|---|---|---|
| Hit@5 | 0.93 | 1.00 |
| Precision@5 | 0.43 | 0.43 |
| Time-recall@5 | 0.50 | 0.93 |
| MRR | 0.75 | 0.93 |

Time-recall@5 is the share of the labelled time range covered by the top 5 chunks. Longer chunks cover more time, which contributes to the increase.

## Limitations

- The test set is small, covers only 3 lectures, and was labelled from the transcripts.
- The evaluation measures retrieval only. Answer quality has been checked by hand on a few questions.
- The 1B model can miss points or make mistakes. Citations do not always appear.
- On a CPU-only laptop, one measured question took about 32 seconds, mostly spent reading the prompt.
- Transcripts contain speech recognition and translation errors.
- Lectures cannot be uploaded from the app yet.

## Credits

The sample transcripts come from the Sigma Web Development Course by CodeWithHarry.

## Author

Pragati Sharma, B.Tech Electronics Engineering
