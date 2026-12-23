
# AI Video Assistant

### An Integrated System for Video Transcription, Summarisation and Question Answering

## About the Project

AI Video Assistant is an AI-powered application developed using Python and Streamlit. It helps users understand lengthy videos without watching them completely.

The application accepts YouTube video URLs and locally uploaded video files. It extracts audio, converts speech into text, generates structured summaries, and answers questions based on the video transcript.

The project uses Faster-Whisper for speech recognition and Qwen2.5 through Ollama for AI-based summarisation and question answering. The language model runs locally, without requiring paid external AI APIs.

## Features

- Upload local video files.
- Process videos using YouTube URLs.
- Automatic audio extraction.
- Speech-to-text transcription.
- AI-powered structured summarisation.
- Question answering based on video transcripts.
- Local language model execution.
- Simple and interactive Streamlit interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and user interface |
| Faster-Whisper | Speech-to-text transcription |
| FFmpeg | Audio extraction and conversion |
| yt-dlp | YouTube video downloading |
| Ollama | Local language model execution |
| Qwen2.5 1.5B | Summarisation and question answering |
| Pydub | Audio processing |

## System Workflow

1. The user uploads a video or enters a YouTube URL.
2. yt-dlp downloads the video when a YouTube URL is provided.
3. FFmpeg and Pydub extract and process the audio.
4. Audio is converted into 16 kHz mono WAV format.
5. Faster-Whisper converts the speech into text.
6. The transcript is divided into smaller chunks.
7. Qwen2.5 generates summaries of individual chunks.
8. The generated notes are combined into a structured summary.
9. Users can ask questions based on the transcript.
10. Results are displayed through the Streamlit interface.

## Summarisation Approach

The application follows a two-stage summarisation approach:

**Stage 1: Chunk-Level Summarisation**

The transcript is divided into smaller chunks, and individual summaries are generated for each chunk.

**Stage 2: Final Summary Generation**

The generated notes are combined to create a comprehensive summary containing:

- Video Overview
- Topic Explanation
- Important Concepts
- Examples
- Processes
- Key Takeaways
- Conclusion

## Project Structure

```text
AI_Video_Assistant/
│
├── core/
│   ├── config.py
│   ├── qa.py
│   ├── summarizer.py
│   ├── transcriber.py
│   ├── video_downloader.py
│   └── video_processor.py
│
├── utils/
│   └── __init__.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/mahekmishra/AI-Video-Assistant.git
cd AI-Video-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama

Download and install Ollama from:

https://ollama.com/

Pull the required Qwen2.5 model:

```bash
ollama pull qwen2.5:1.5b
```

Make sure Ollama is running before starting the application.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Current Limitations

- The Tiny speech recognition model may misrecognise technical vocabulary.
- Question answering currently uses the first 10,000 characters of the transcript.
- Processing time depends on video length and available hardware.
- The quality of generated summaries depends on the language model.

## Future Scope

- Multilingual summarisation.
- Timestamp-based video navigation.
- Question answering across the complete transcript.
- PDF and DOCX export functionality.
- GPU acceleration.
- Support for additional video platforms.
- Improved speech recognition accuracy.

## Application Screenshots

### 1. Home Page <img width="1915" height="958" alt="home" src="https://github.com/user-attachments/assets/afc6a81a-c126-4f9a-add0-4371040faa51" />
### 2. Video Input <img width="1917" height="965" alt="video-input" src="https://github.com/user-attachments/assets/68cfad81-df09-4913-8360-2cefcdaacb1c" />
### 3. Video Transcription <img width="1917" height="967" alt="transcript" src="https://github.com/user-attachments/assets/a04b1d46-cb17-43e0-a9b0-a7c26e81f526" />
### 4. AI-Generated Summary <img width="1916" height="965" alt="summary" src="https://github.com/user-attachments/assets/4d85793c-6355-4492-8394-7d3cb2da33fe" />
### 5. Interactive Video Chat (Q&A) <img width="1917" height="952" alt="question-answering" src="https://github.com/user-attachments/assets/c400d8a7-6522-4f12-b29f-a0e153554541" />





## Developed By

**Priyanjal Yadav** 

Department of Computer Science and Engineering (Data Science)  
Shri Shankaracharya Technical Campus, Bhilai, Chhattisgarh, India.
