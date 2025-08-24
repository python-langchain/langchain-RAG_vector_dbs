# Vector Database Introduction Project

A hands-on project demonstrating vector database concepts using LangChain, Pinecone, and Google's Generative AI for document ingestion and retrieval-augmented generation (RAG).

## Overview

This project implements a complete RAG (Retrieval-Augmented Generation) pipeline that:
- Ingests text documents and converts them into vector embeddings
- Stores embeddings in a Pinecone vector database
- Retrieves relevant context based on user queries
- Generates informed responses using LLM models

## Features

- **Document Ingestion**: Loads and processes text documents using LangChain's TextLoader
- **Text Chunking**: Splits documents into manageable chunks for better retrieval
- **Vector Embeddings**: Uses Google's Gemini embedding model to create vector representations
- **Vector Storage**: Stores embeddings in Pinecone vector database
- **Retrieval System**: Implements similarity search for relevant context retrieval
- **Multiple LLM Support**: Compatible with both Google Gemini and Ollama (Llama3) models
- **Custom RAG Chain**: Implements a custom retrieval-augmented generation pipeline

## Project Structure

```
intro_to_vector_dbs/
├── main.py              # Main retrieval and query processing script
├── ingestion.py         # Document ingestion and embedding generation
├── pincone_service.py   # Pinecone index management utilities
├── mediumblog1.txt      # Sample document for ingestion
├── Pipfile              # Python dependencies
├── Pipfile.lock         # Locked dependency versions
└── README.md            # Project documentation
```

## Prerequisites

- Python 3.13
- Pipenv for dependency management
- Google API key for Gemini embeddings/LLM
- Pinecone API key for vector database
- Ollama (optional, for local LLM)

## Environment Setup

1. **Clone and navigate to the project:**
   ```bash
   cd intro_to_vector_dbs
   ```

2. **Install dependencies:**
   ```bash
   pipenv install
   pipenv shell
   ```

3. **Create a `.env` file with the following variables:**
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   PINECONE_API_KEY=your_pinecone_api_key_here
   INDEX_NAME=your_pinecone_index_name
   DIMENSION=768
   ```

4. **Install Ollama (optional, for local LLM):**
   ```bash
   # Follow instructions at https://ollama.ai/
   ollama pull llama3
   ```

## Usage

### 1. Document Ingestion

First, ingest your documents into the vector database:

```bash
python ingestion.py
```

This script will:
- Load the sample document (`mediumblog1.txt`)
- Split it into chunks
- Generate embeddings using Google's Gemini model
- Create a Pinecone index (if it doesn't exist)
- Store the embeddings in Pinecone

### 2. Query and Retrieval

Run the main script to query the vector database:

```bash
python main.py
```

This will:
- Initialize the vector store connection
- Process a sample query about Pinecone
- Retrieve relevant context from the vector database
- Generate a response using the configured LLM

## Key Components

### Embedding Models
- **Google Gemini**: `models/gemini-embedding-001` for high-quality embeddings
- **Ollama**: Local alternative for embedding generation

### LLM Models
- **Google Gemini**: `models/gemini-2.0-flash-lite` for cloud-based generation
- **Ollama Llama3**: Local model for privacy-focused applications

### Vector Database
- **Pinecone**: Serverless vector database with cosine similarity
- **AWS US-East-1**: Default cloud region for deployment

## Customization

### Changing the Query
Edit the `query` variable in `main.py`:
```python
query = "Your custom question here"
```

### Using Different Documents
Replace `mediumblog1.txt` with your document and update the file path in `ingestion.py`:
```python
loader = TextLoader("path/to/your/document.txt")
```

### Adjusting Chunk Size
Modify the text splitter parameters in `ingestion.py`:
```python
text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
```

### Custom Prompt Template
The project includes a custom RAG prompt template that can be modified in `main.py` to change the response style and format.

## Dependencies

- **langchain**: Core LangChain functionality
- **langchain-pinecone**: Pinecone vector store integration
- **langchain-google-genai**: Google Generative AI integration
- **langchain-ollama**: Ollama model integration
- **langchain-community**: Community document loaders
- **python-dotenv**: Environment variable management
- **pinecone**: Pinecone vector database client

## Learning Objectives

This project demonstrates:
- Vector database concepts and implementation
- Document embedding and retrieval techniques
- RAG (Retrieval-Augmented Generation) architecture
- LangChain framework usage
- Integration of multiple AI services
- Production-ready vector search systems

## Troubleshooting

### Common Issues

1. **API Key Errors**: Ensure all API keys are correctly set in the `.env` file
2. **Index Creation**: Check Pinecone dashboard if index creation fails
3. **Dimension Mismatch**: Ensure the `DIMENSION` environment variable matches your embedding model
4. **Ollama Connection**: Verify Ollama is running locally if using local models

### Debug Mode

Add debug logging to troubleshoot issues:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Next Steps

- Experiment with different embedding models
- Try various text splitting strategies
- Implement semantic search with metadata filtering
- Add support for multiple document formats
- Explore advanced retrieval techniques

## License

This project is for educational purposes and demonstrates vector database concepts using modern AI tools.
