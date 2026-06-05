# API Documentation - Project Lens

## Base URL
`http://localhost:8000`

---

## 1. Analyze Repository
Performs static structure scan on a public repository URL to extract metadata, languages, and frameworks.

- **Endpoint**: `/analyze`
- **Method**: `POST`
- **Content-Type**: `application/json`

### Request Payload
```json
{
  "url": "https://github.com/username/repository",
  "branch": "main"
}
```

### Success Response (200 OK)
```json
{
  "repository_name": "repository",
  "primary_language": "Python",
  "languages": [
    {
      "language": "Python",
      "percentage": 85.0
    },
    {
      "language": "Markdown",
      "percentage": 15.0
    }
  ],
  "detected_frameworks": [
    "FastAPI"
  ],
  "file_count": 8,
  "estimated_loc": 1200,
  "structure_summary": "Repository contains 8 files with a heavy footprint in Python. Detected frameworks: FastAPI."
}
```

### Error Response (500 Internal Server Error)
```json
{
  "detail": "Failed to parse repository content."
}
```
