# Text Processor Test Tools

Test tools for Text Processing operations using local models.

## Models Used

- **Chat/Describe**: `google/flan-t5-base` (local)
- **Q&A**: `deepset/roberta-base-squad2` (local)
- **Summarization**: `facebook/bart-large-cnn` (local)
- **Translation**: `facebook/nllb-200-distilled-600M` (local)

## Running Tests

```bash
python test_text_processor.py
```

## Test Operations

1. **Chat Bot** - Test conversational AI
2. **Describe Topic** - Test topic explanation
3. **Document Q&A** - Test question answering
4. **Summarize Text** - Test text summarization
5. **Translate Text** - Test translation to multiple languages

## Expected Behavior

- All models load locally without API calls
- Processing completes successfully
- Results are displayed clearly

