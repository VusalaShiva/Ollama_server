# Image Processor Test Tools

Test tools for Image Processing operations using local models.

## Models Used

- **Image Captioning**: `Salesforce/blip-image-captioning-base` (local)
- **Story Generation**: BLIP + `google/flan-t5-base` (local)
- **Image Prompt**: `Salesforce/blip-image-captioning-base` (local)

## Running Tests

```bash
python test_image_processor.py
```

**Note**: You'll need to provide a test image file (JPG, PNG) for testing.

## Test Operations

1. **Image Caption** - Test short caption generation
2. **Story Generation** - Test detailed story from image
3. **Image Prompt** - Test Stable Diffusion prompt generation

## Expected Behavior

- BLIP model loads locally
- Image processing completes successfully
- Captions and prompts are generated correctly

