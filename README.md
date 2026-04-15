## Architecture

- Schemas: Data validation (Pydantic)
- Services: Business logic
- Main: API endpoints

## Data Validation

- Email validation using EmailStr
- Password constraints (min/max length)
- Optional fields with limits

## Error Handling

- Custom error handling using HTTPException
- Business logic validation (duplicate users)
- Proper HTTP status codes (201, 400)

## Async Processing

- Non-blocking request handling
- Simulated I/O operations using asyncio
- Improved concurrency handling

## Project Structure

- routers/: API route modules
- schemas/: data validation
- services/: business logic
- main.py: application entry point