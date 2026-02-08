# API Usage Examples

Complete examples for using the AI Empathy Diary API.

## Table of Contents

1. [Python Client](#python-client)
2. [JavaScript/TypeScript Client](#javascripttypescript-client)
3. [cURL Examples](#curl-examples)
4. [Error Handling](#error-handling)
5. [Best Practices](#best-practices)

## Python Client

### Basic Usage

```python
import httpx
import asyncio

BASE_URL = "http://localhost:8000"

async def analyze_and_save_entry(text: str):
    """Analyze entry and save to database."""
    async with httpx.AsyncClient() as client:
        # Step 1: Analyze entry
        analyze_response = await client.post(
            f"{BASE_URL}/api/analyze",
            json={"text": text}
        )
        analyze_response.raise_for_status()
        result = analyze_response.json()

        print(f"Emotion: {result['emotion']}")
        print(f"Response: {result['ai_response']}")

        # Step 2: Save entry
        save_response = await client.post(
            f"{BASE_URL}/api/entries",
            json={
                "text": text,
                "emotion": result['emotion'],
                "ai_response": result['ai_response']
            }
        )
        save_response.raise_for_status()
        saved_entry = save_response.json()

        print(f"Entry saved with ID: {saved_entry['id']}")
        return saved_entry

# Run
asyncio.run(analyze_and_save_entry("오늘 정말 좋은 하루였어요!"))
```

### Retrieve Entries

```python
async def get_all_entries():
    """Get all diary entries."""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/api/entries")
        response.raise_for_status()
        data = response.json()

        print(f"Total entries: {data['total']}")
        for entry in data['entries']:
            print(f"\nID: {entry['id']}")
            print(f"Date: {entry['created_at']}")
            print(f"Text: {entry['text']}")
            print(f"Emotion: {entry['emotion']}")
            print(f"AI Response: {entry['ai_response']}")

asyncio.run(get_all_entries())
```

### Delete Entry

```python
async def delete_entry(entry_id: int):
    """Delete a specific entry."""
    async with httpx.AsyncClient() as client:
        response = await client.delete(f"{BASE_URL}/api/entries/{entry_id}")

        if response.status_code == 204:
            print(f"Entry {entry_id} deleted successfully")
        elif response.status_code == 404:
            print(f"Entry {entry_id} not found")

asyncio.run(delete_entry(1))
```

### Complete Python Client Class

```python
import httpx
from typing import List, Optional
from datetime import datetime

class DiaryClient:
    """Client for AI Empathy Diary API."""

    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.client = httpx.AsyncClient(timeout=30.0)

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        await self.client.aclose()

    async def analyze(self, text: str) -> dict:
        """Analyze diary entry."""
        response = await self.client.post(
            f"{self.base_url}/api/analyze",
            json={"text": text}
        )
        response.raise_for_status()
        return response.json()

    async def create_entry(self, text: str, emotion: str, ai_response: str) -> dict:
        """Create new diary entry."""
        response = await self.client.post(
            f"{self.base_url}/api/entries",
            json={
                "text": text,
                "emotion": emotion,
                "ai_response": ai_response
            }
        )
        response.raise_for_status()
        return response.json()

    async def get_entries(self, limit: int = 100, offset: int = 0) -> dict:
        """Get all diary entries."""
        response = await self.client.get(
            f"{self.base_url}/api/entries",
            params={"limit": limit, "offset": offset}
        )
        response.raise_for_status()
        return response.json()

    async def get_entry(self, entry_id: int) -> dict:
        """Get single diary entry."""
        response = await self.client.get(f"{self.base_url}/api/entries/{entry_id}")
        response.raise_for_status()
        return response.json()

    async def delete_entry(self, entry_id: int) -> bool:
        """Delete diary entry."""
        response = await self.client.delete(f"{self.base_url}/api/entries/{entry_id}")
        return response.status_code == 204

    async def analyze_and_save(self, text: str) -> dict:
        """Analyze entry and save in one operation."""
        # Analyze
        analysis = await self.analyze(text)

        # Save
        entry = await self.create_entry(
            text=text,
            emotion=analysis['emotion'],
            ai_response=analysis['ai_response']
        )

        return entry

# Usage
async def main():
    async with DiaryClient() as client:
        # Analyze and save
        entry = await client.analyze_and_save("오늘 정말 좋은 하루였어요!")
        print(f"Created entry: {entry['id']}")

        # Get all entries
        entries = await client.get_entries()
        print(f"Total entries: {entries['total']}")

asyncio.run(main())
```

## JavaScript/TypeScript Client

### Fetch API

```javascript
const BASE_URL = 'http://localhost:8000';

// Analyze entry
async function analyzeEntry(text) {
  const response = await fetch(`${BASE_URL}/api/analyze`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ text }),
  });

  if (!response.ok) {
    throw new Error(`Analysis failed: ${response.statusText}`);
  }

  return await response.json();
}

// Create entry
async function createEntry(text, emotion, aiResponse) {
  const response = await fetch(`${BASE_URL}/api/entries`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      text,
      emotion,
      ai_response: aiResponse,
    }),
  });

  if (!response.ok) {
    throw new Error(`Create failed: ${response.statusText}`);
  }

  return await response.json();
}

// Get all entries
async function getEntries() {
  const response = await fetch(`${BASE_URL}/api/entries`);

  if (!response.ok) {
    throw new Error(`Get entries failed: ${response.statusText}`);
  }

  return await response.json();
}

// Delete entry
async function deleteEntry(entryId) {
  const response = await fetch(`${BASE_URL}/api/entries/${entryId}`, {
    method: 'DELETE',
  });

  return response.status === 204;
}

// Analyze and save
async function analyzeAndSave(text) {
  try {
    // Analyze
    const analysis = await analyzeEntry(text);
    console.log('Emotion:', analysis.emotion);
    console.log('Response:', analysis.ai_response);

    // Save
    const entry = await createEntry(text, analysis.emotion, analysis.ai_response);
    console.log('Entry saved with ID:', entry.id);

    return entry;
  } catch (error) {
    console.error('Error:', error);
    throw error;
  }
}

// Usage
analyzeAndSave('오늘 정말 좋은 하루였어요!');
```

### TypeScript Client Class

```typescript
interface AnalyzeResponse {
  emotion: string;
  ai_response: string;
}

interface DiaryEntry {
  id: number;
  text: string;
  emotion: string;
  ai_response: string;
  created_at: string;
}

interface EntriesResponse {
  entries: DiaryEntry[];
  total: number;
}

class DiaryClient {
  constructor(private baseUrl: string = 'http://localhost:8000') {}

  async analyze(text: string): Promise<AnalyzeResponse> {
    const response = await fetch(`${this.baseUrl}/api/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text }),
    });

    if (!response.ok) {
      throw new Error(`Analysis failed: ${response.statusText}`);
    }

    return await response.json();
  }

  async createEntry(
    text: string,
    emotion: string,
    aiResponse: string
  ): Promise<DiaryEntry> {
    const response = await fetch(`${this.baseUrl}/api/entries`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        text,
        emotion,
        ai_response: aiResponse,
      }),
    });

    if (!response.ok) {
      throw new Error(`Create entry failed: ${response.statusText}`);
    }

    return await response.json();
  }

  async getEntries(limit = 100, offset = 0): Promise<EntriesResponse> {
    const url = new URL(`${this.baseUrl}/api/entries`);
    url.searchParams.set('limit', limit.toString());
    url.searchParams.set('offset', offset.toString());

    const response = await fetch(url.toString());

    if (!response.ok) {
      throw new Error(`Get entries failed: ${response.statusText}`);
    }

    return await response.json();
  }

  async getEntry(entryId: number): Promise<DiaryEntry> {
    const response = await fetch(`${this.baseUrl}/api/entries/${entryId}`);

    if (!response.ok) {
      if (response.status === 404) {
        throw new Error('Entry not found');
      }
      throw new Error(`Get entry failed: ${response.statusText}`);
    }

    return await response.json();
  }

  async deleteEntry(entryId: number): Promise<boolean> {
    const response = await fetch(`${this.baseUrl}/api/entries/${entryId}`, {
      method: 'DELETE',
    });

    return response.status === 204;
  }

  async analyzeAndSave(text: string): Promise<DiaryEntry> {
    const analysis = await this.analyze(text);
    return await this.createEntry(text, analysis.emotion, analysis.ai_response);
  }
}

// Usage
const client = new DiaryClient();

async function example() {
  try {
    const entry = await client.analyzeAndSave('오늘 정말 좋은 하루였어요!');
    console.log('Created entry:', entry);

    const entries = await client.getEntries();
    console.log('Total entries:', entries.total);
  } catch (error) {
    console.error('Error:', error);
  }
}

example();
```

## cURL Examples

### Analyze Entry

```bash
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "오늘 정말 좋은 하루였어요!"}'
```

### Create Entry

```bash
curl -X POST http://localhost:8000/api/entries \
  -H "Content-Type: application/json" \
  -d '{
    "text": "오늘 정말 좋은 하루였어요!",
    "emotion": "행복",
    "ai_response": "정말 좋은 하루를 보내셨네요!"
  }'
```

### Get All Entries

```bash
curl http://localhost:8000/api/entries
```

### Get All Entries with Pagination

```bash
curl "http://localhost:8000/api/entries?limit=10&offset=0"
```

### Get Single Entry

```bash
curl http://localhost:8000/api/entries/1
```

### Delete Entry

```bash
curl -X DELETE http://localhost:8000/api/entries/1
```

### Health Check

```bash
curl http://localhost:8000/health
```

## Error Handling

### Python

```python
import httpx

async def safe_analyze(text: str):
    """Analyze entry with error handling."""
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                f"{BASE_URL}/api/analyze",
                json={"text": text}
            )
            response.raise_for_status()
            return response.json()

    except httpx.TimeoutException:
        print("Request timed out. Please try again.")
        return None
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 422:
            print("Invalid input. Text must be 3-300 characters.")
        elif e.response.status_code == 500:
            print("Server error. AI service may be unavailable.")
        else:
            print(f"HTTP error: {e.response.status_code}")
        return None
    except httpx.ConnectError:
        print("Cannot connect to server. Is it running?")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None
```

### JavaScript

```javascript
async function safeAnalyze(text) {
  try {
    const response = await fetch(`${BASE_URL}/api/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text }),
    });

    if (!response.ok) {
      const error = await response.json();

      if (response.status === 422) {
        console.error('Invalid input:', error.detail);
      } else if (response.status === 500) {
        console.error('Server error:', error.detail);
      } else {
        console.error('Error:', error);
      }

      return null;
    }

    return await response.json();

  } catch (error) {
    if (error instanceof TypeError && error.message.includes('fetch')) {
      console.error('Network error. Is the server running?');
    } else {
      console.error('Unexpected error:', error);
    }
    return null;
  }
}
```

## Best Practices

### 1. Always Validate Input

```python
def validate_diary_text(text: str) -> bool:
    """Validate diary text before sending."""
    text = text.strip()
    return 3 <= len(text) <= 300

text = input("Write your diary entry: ")
if validate_diary_text(text):
    result = await analyze_entry(text)
else:
    print("Text must be between 3 and 300 characters")
```

### 2. Use Timeouts

```python
# Set appropriate timeout
client = httpx.AsyncClient(timeout=30.0)
```

```javascript
// Use AbortController for timeout
const controller = new AbortController();
const timeoutId = setTimeout(() => controller.abort(), 30000);

fetch(url, { signal: controller.signal })
  .finally(() => clearTimeout(timeoutId));
```

### 3. Handle Rate Limiting

```python
import time
from functools import wraps

def rate_limit(calls_per_minute=20):
    """Rate limiting decorator."""
    min_interval = 60.0 / calls_per_minute
    last_called = [0.0]

    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            wait_time = min_interval - elapsed

            if wait_time > 0:
                await asyncio.sleep(wait_time)

            last_called[0] = time.time()
            return await func(*args, **kwargs)
        return wrapper
    return decorator

@rate_limit(calls_per_minute=20)
async def analyze_entry(text: str):
    # ... implementation
```

### 4. Retry Logic

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=1, max=10)
)
async def analyze_with_retry(text: str):
    """Analyze with automatic retry on failure."""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{BASE_URL}/api/analyze",
            json={"text": text}
        )
        response.raise_for_status()
        return response.json()
```

### 5. Batch Operations

```python
async def analyze_multiple_entries(texts: List[str]):
    """Analyze multiple entries efficiently."""
    async with httpx.AsyncClient() as client:
        tasks = [
            client.post(
                f"{BASE_URL}/api/analyze",
                json={"text": text}
            )
            for text in texts
        ]
        responses = await asyncio.gather(*tasks, return_exceptions=True)

        results = []
        for response in responses:
            if isinstance(response, Exception):
                results.append(None)
            else:
                results.append(response.json() if response.status_code == 200 else None)

        return results
```

### 6. Caching Responses

```python
from functools import lru_cache
import hashlib

class CachedDiaryClient:
    def __init__(self):
        self.cache = {}

    def _hash_text(self, text: str) -> str:
        return hashlib.md5(text.encode()).hexdigest()

    async def analyze(self, text: str):
        cache_key = self._hash_text(text)

        if cache_key in self.cache:
            print("Returning cached result")
            return self.cache[cache_key]

        # Call API
        result = await analyze_entry(text)
        self.cache[cache_key] = result
        return result
```

## Integration Examples

### React Integration

```typescript
import { useState } from 'react';

function DiaryForm() {
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);

    try {
      const client = new DiaryClient();
      const entry = await client.analyzeAndSave(text);
      setResult(entry);
      setText('');
    } catch (error) {
      console.error('Error:', error);
      alert('Failed to save entry');
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <textarea
        value={text}
        onChange={(e) => setText(e.target.value)}
        maxLength={300}
        placeholder="How was your day?"
      />
      <button type="submit" disabled={loading || text.length < 3}>
        {loading ? 'Analyzing...' : 'Submit'}
      </button>

      {result && (
        <div>
          <p>Emotion: {result.emotion}</p>
          <p>Response: {result.ai_response}</p>
        </div>
      )}
    </form>
  );
}
```

### Vue Integration

```vue
<template>
  <div>
    <form @submit.prevent="submitEntry">
      <textarea
        v-model="text"
        maxlength="300"
        placeholder="How was your day?"
      />
      <button :disabled="loading || text.length < 3">
        {{ loading ? 'Analyzing...' : 'Submit' }}
      </button>
    </form>

    <div v-if="result">
      <p>Emotion: {{ result.emotion }}</p>
      <p>Response: {{ result.ai_response }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const text = ref('');
const loading = ref(false);
const result = ref(null);

const submitEntry = async () => {
  loading.value = true;

  try {
    const client = new DiaryClient();
    result.value = await client.analyzeAndSave(text.value);
    text.value = '';
  } catch (error) {
    console.error('Error:', error);
    alert('Failed to save entry');
  } finally {
    loading.value = false;
  }
};
</script>
```
