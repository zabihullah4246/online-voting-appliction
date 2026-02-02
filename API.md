# REST API Documentation

## Online Voting System - JSON API Endpoints

All API endpoints return JSON responses. No authentication required for public endpoints.

---

## 📊 Public Endpoints (No Login Required)

### Get Election Statistics
**Endpoint**: `GET /api/stats`

**Response**:
```json
{
  "total_students": 10,
  "total_votes": 8,
  "voting_open": true,
  "total_candidates": 3,
  "top_candidate": "Candidate A",
  "top_votes": 5
}
```

**Example**:
```bash
curl http://localhost:5000/api/stats
```

---

### Get All Candidates
**Endpoint**: `GET /api/candidates`

**Response**:
```json
[
  {
    "name": "Candidate A",
    "votes": 5
  },
  {
    "name": "Candidate B",
    "votes": 3
  },
  {
    "name": "Candidate C",
    "votes": 0
  }
]
```

**Example**:
```bash
curl http://localhost:5000/api/candidates
```

---

### Get Election Results
**Endpoint**: `GET /api/results`

**Response**:
```json
{
  "total_votes": 8,
  "results": [
    {
      "candidate": "Candidate A",
      "votes": 5,
      "percentage": 62.5
    },
    {
      "candidate": "Candidate B",
      "votes": 3,
      "percentage": 37.5
    }
  ]
}
```

**Example**:
```bash
curl http://localhost:5000/api/results
```

---

### Get Voting Status
**Endpoint**: `GET /api/voting-status`

**Response**:
```json
{
  "voting_open": true
}
```

**Example**:
```bash
curl http://localhost:5000/api/voting-status
```

---

## 🔐 Admin-Only Endpoints

### Create Database Backup
**Endpoint**: `POST /api/admin/backup`

**Requirements**:
- Must be logged in as admin
- CSRF token required

**Response**:
```json
{
  "success": true,
  "message": "Backup created"
}
```

**Example**:
```bash
curl -X POST http://localhost:5000/api/admin/backup \
  -H "Content-Type: application/json" \
  -d '{"csrf_token": "..."}'
```

---

## 📝 Usage Examples

### JavaScript (Fetch API)

**Get Results**:
```javascript
fetch('/api/results')
  .then(response => response.json())
  .then(data => console.log(data));
```

**Get Candidates**:
```javascript
fetch('/api/candidates')
  .then(response => response.json())
  .then(data => data.forEach(c => console.log(c.name, c.votes)));
```

**Check Voting Status**:
```javascript
fetch('/api/voting-status')
  .then(response => response.json())
  .then(data => {
    if (data.voting_open) {
      console.log('Voting is open!');
    } else {
      console.log('Voting is closed');
    }
  });
```

### Python

**Get Statistics**:
```python
import requests

response = requests.get('http://localhost:5000/api/stats')
stats = response.json()
print(f"Total votes: {stats['total_votes']}")
print(f"Voting open: {stats['voting_open']}")
```

**Get Results**:
```python
import requests

response = requests.get('http://localhost:5000/api/results')
results = response.json()

for result in results['results']:
    print(f"{result['candidate']}: {result['votes']} votes ({result['percentage']}%)")
```

---

## 📱 Mobile App Integration

You can use these endpoints to build mobile apps:

**Example Flutter Code**:
```dart
Future<Map> getElectionStats() async {
  final response = await http.get(
    Uri.parse('http://localhost:5000/api/stats'),
  );
  return json.decode(response.body);
}

Future<List> getResults() async {
  final response = await http.get(
    Uri.parse('http://localhost:5000/api/results'),
  );
  var results = json.decode(response.body);
  return results['results'];
}
```

---

## 🔄 Rate Limiting

No rate limiting is currently implemented. For production, consider adding rate limiting middleware.

---

## 🔒 Security Notes

- Public endpoints expose vote counts (by design)
- Admin endpoints require authentication
- CSRF tokens required for POST requests
- All requests should use HTTPS in production

---

## 📊 Data Formats

### Statistics Object
```typescript
{
  total_students: number,     // Total registered students
  total_votes: number,        // Total votes cast
  voting_open: boolean,       // Is voting currently open
  total_candidates: number,   // Number of candidates
  top_candidate: string,      // Leading candidate name
  top_votes: number          // Votes for leading candidate
}
```

### Candidate Object
```typescript
{
  name: string,   // Candidate name
  votes: number   // Number of votes received
}
```

### Result Object
```typescript
{
  candidate: string,   // Candidate name
  votes: number,      // Number of votes
  percentage: number  // Percentage of total votes
}
```

---

## 🐛 Error Handling

All endpoints return HTTP 200 on success. In case of errors, check the response status code:

- **200**: Success
- **400**: Bad request
- **401**: Unauthorized
- **403**: Forbidden
- **404**: Not found
- **500**: Server error

---

## 🚀 Future Endpoints (Planned)

- `POST /api/vote` - Cast a vote (requires student login)
- `POST /api/candidates` - Add candidate (admin only)
- `DELETE /api/candidates/:name` - Delete candidate (admin only)
- `POST /api/voting/open` - Open voting (admin only)
- `POST /api/voting/close` - Close voting (admin only)

---

**API Version**: 1.0  
**Last Updated**: January 2026
