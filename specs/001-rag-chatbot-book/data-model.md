# Data Model: Integrated RAG Chatbot for Published Book

## Entity: BookChunk

**Description**: Represents a semantically meaningful segment of book content

**Fields**:
- `chunk_id` (string): Unique identifier for the chunk
- `book_id` (string): Reference to the book this chunk belongs to
- `section_reference` (string): Section or chapter identifier (e.g., "Chapter 3", "Section 2.1")
- `page_reference` (string): Page number or range where this content appears
- `content` (text): The actual text content of the chunk
- `embedding` (vector): Vector representation of the content for semantic search
- `metadata` (json): Additional metadata such as content type, tags, etc.
- `created_at` (timestamp): When the chunk was created/ingested
- `updated_at` (timestamp): When the chunk was last updated

**Relationships**:
- Belongs to one `Book`
- Associated with many `Retrieval` operations

**Validation Rules**:
- `chunk_id` must be unique within the system
- `content` must not be empty
- `embedding` must be a valid vector representation
- `section_reference` and `page_reference` must be provided

## Entity: ChatSession

**Description**: Represents a user's conversation session with the chatbot

**Fields**:
- `session_id` (string): Unique identifier for the session
- `user_id` (string, optional): Reference to the user (if authenticated)
- `created_at` (timestamp): When the session started
- `updated_at` (timestamp): When the session was last active
- `is_active` (boolean): Whether the session is currently active
- `metadata` (json): Additional session metadata

**Relationships**:
- Contains many `Message` entities
- Associated with many `UserQuery` entities

**Validation Rules**:
- `session_id` must be unique
- `created_at` must be before `updated_at` if provided

## Entity: Message

**Description**: Represents individual user queries and system responses within a chat session

**Fields**:
- `message_id` (string): Unique identifier for the message
- `session_id` (string): Reference to the chat session
- `sender_type` (enum): Either "user" or "system"
- `content` (text): The actual message content
- `timestamp` (timestamp): When the message was created
- `context_chunks` (array of strings): IDs of chunks used to generate the response
- `query_mode` (enum): Either "full-book" or "selected-text-only"

**Relationships**:
- Belongs to one `ChatSession`
- References many `BookChunk` entities (through context_chunks)

**Validation Rules**:
- `sender_type` must be either "user" or "system"
- `content` must not be empty
- `query_mode` must be either "full-book" or "selected-text-only"
- `session_id` must reference an existing session

## Entity: UserQuery

**Description**: Represents a user's question with processing status and associated context retrieved from book content

**Fields**:
- `query_id` (string): Unique identifier for the query
- `session_id` (string): Reference to the chat session
- `original_query` (text): The user's original question
- `processed_query` (text): The processed version of the query (after sanitization)
- `selected_text` (text, optional): Text selected by user for selected-text-only queries
- `retrieval_results` (json): Results from the vector search operation
- `processing_status` (enum): Status of query processing (e.g., "pending", "completed", "failed")
- `timestamp` (timestamp): When the query was submitted
- `response` (text): The generated response to the query
- `context_attribution` (json): Attribution of which book chunks contributed to the response

**Relationships**:
- Belongs to one `ChatSession`
- References many `BookChunk` entities (through retrieval_results)

**Validation Rules**:
- `original_query` must not be empty
- `processing_status` must be one of the allowed values
- `context_attribution` must reference valid BookChunk IDs

## Entity: Book

**Description**: Represents a book that has been ingested into the system

**Fields**:
- `book_id` (string): Unique identifier for the book
- `title` (string): Title of the book
- `author` (string): Author of the book
- `isbn` (string, optional): ISBN of the book
- `publication_date` (date): Date of publication
- `total_chunks` (integer): Number of chunks this book has been divided into
- `ingestion_status` (enum): Status of book ingestion (e.g., "completed", "in-progress", "failed")
- `created_at` (timestamp): When the book was added to the system
- `updated_at` (timestamp): When the book record was last updated

**Relationships**:
- Contains many `BookChunk` entities
- Associated with many `ChatSession` entities (through queries)

**Validation Rules**:
- `book_id` must be unique
- `title` must not be empty
- `total_chunks` must be a non-negative integer
- `ingestion_status` must be one of the allowed values

## State Transitions

### ChatSession
- `created` → `active` (when first message is sent)
- `active` → `inactive` (when session times out or is explicitly ended)
- `inactive` → `archived` (after a period of inactivity)

### UserQuery
- `created` → `processing` (when retrieval begins)
- `processing` → `completed` (when response is generated)
- `processing` → `failed` (when an error occurs)
- `completed` → `reviewed` (when quality is verified)

## Indexes

### BookChunk
- Index on `book_id` for efficient retrieval by book
- Index on `embedding` for fast vector similarity search
- Index on `section_reference` for navigation

### ChatSession
- Index on `user_id` for user-specific session retrieval
- Index on `is_active` for active session management

### Message
- Index on `session_id` for session-based message retrieval
- Index on `timestamp` for chronological ordering

### UserQuery
- Index on `session_id` for session-based query retrieval
- Index on `processing_status` for status-based queries
- Index on `timestamp` for chronological ordering