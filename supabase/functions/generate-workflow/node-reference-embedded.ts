/**
 * Embedded Node Reference for AI Agent
 * 
 * This file contains the complete node reference guide embedded as a constant.
 * This eliminates filesystem reads in edge runtime environments.
 * 
 * Last updated: Based on NODE_REFERENCE_FOR_AGENT.md
 */

export const NODE_REFERENCE_CONTENT = `# Node Reference Guide for AI Agent
# Simplified node information for accurate workflow generation

This document provides essential node information in a concise format for the AI agent to generate accurate workflows.

---

## 1. TRIGGER NODES (8 nodes)
**Purpose**: Start workflow execution

### 1.1 chat_trigger
- **Purpose**: Trigger from chat/AI/UI interactions
- **Properties**: None
- **When to use**: Conversational workflows, chat interfaces, UI-triggered workflows

### 1.2 error_trigger
- **Purpose**: Automatically fire when any node fails
- **Properties**: None
- **When to use**: Error handling workflows, error logging, recovery workflows

### 1.3 interval
- **Purpose**: Run workflow at fixed intervals (recurring)
- **Properties**: 
  - Interval (required, text): Format "30s", "5m", "1h" (default: "10m")
- **When to use**: Periodic tasks, polling, scheduled maintenance, recurring operations

### 1.4 manual_trigger
- **Purpose**: Start workflow manually (testing/debugging)
- **Properties**: None
- **When to use**: Manual execution, testing, debugging, one-time operations

### 1.5 schedule
- **Purpose**: Execute at specific times (daily schedule)
- **Properties**: 
  - Time (required, time): HH:MM format (default: "09:00")
  - Timezone (required, select): e.g., "Asia/Kolkata", "UTC", "America/New_York"
- **When to use**: Daily scheduled tasks, time-based execution

### 1.6 webhook
- **Purpose**: Trigger from HTTP requests
- **Properties**: 
  - Method (required, select): GET, POST, PUT (default: POST)
- **When to use**: External API integrations, webhook receivers
- **Data access**: GET uses {{input.query}}, POST/PUT uses {{input.body}}

### 1.7 workflow_trigger
- **Purpose**: Trigger from another workflow
- **Properties**: 
  - Source Workflow ID (required, text)
- **When to use**: Workflow composition, chaining workflows

### 1.8 form
- **Purpose**: Trigger from form submissions (blocks until submission)
- **Properties**: 
  - Allow Multiple Submissions (boolean, default: true)
  - Require Authentication (boolean, default: false)
  - Enable CAPTCHA (boolean, default: false)
- **When to use**: User data collection, form-based workflows
- **Data access**: {{input.data}} after submission

---

## 2. CORE LOGIC NODES (10 nodes)
**Purpose**: Control flow and conditional logic

### 2.1 error_handler
- **Purpose**: Handle errors gracefully with retries
- **Properties**: 
  - Max Retries (number, default: 3)
  - Retry Delay (ms) (number, default: 1000)
  - Fallback Value (JSON)
- **When to use**: Wrap unreliable operations (API calls, database), need retry logic

### 2.2 filter
- **Purpose**: Filter array items by condition
- **Properties**: 
  - Array Expression (required, text): e.g., "{{input.items}}"
  - Filter Condition (required, text): JavaScript condition using "item", e.g., "item.status === 'active'"
- **When to use**: Filter arrays, conditional data selection

### 2.3 if_else
- **Purpose**: Conditional branching (true/false paths)
- **Properties**: 
  - Condition (required, text): JavaScript expression, e.g., "{{input.value}} > 10"
- **When to use**: Two-path conditional logic, true/false branching
- **Note**: Connect two output edges (true path and false path)

### 2.4 loop
- **Purpose**: Iterate over array items
- **Properties**: 
  - Array Expression (required, text): e.g., "{{input.items}}"
  - Max Iterations (number, default: 100)
- **When to use**: Process each item in array, batch operations
- **Data access**: Current item as {{input.item}} or {{item}}, index as {{input.index}}

### 2.5 merge
- **Purpose**: Merge multiple inputs into one output
- **Properties**: 
  - Mode (select): "merge" (merge objects), "append" (append to array), "key_based", "wait_all", "concat" (default: "merge")
  - Merge Key (text): For key-based merge mode
- **When to use**: Combine data from multiple paths, merge parallel branches

### 2.6 noop
- **Purpose**: Pass input through unchanged (pass-through)
- **Properties**: None
- **When to use**: Debugging, workflow organization, placeholder

### 2.7 split_in_batches
- **Purpose**: Split array into smaller batches
- **Properties**: 
  - Array Expression (required, text): e.g., "{{input.items}}"
  - Batch Size (required, number, default: 10)
- **When to use**: Process large arrays in chunks, respect rate limits, batch operations

### 2.8 stop_and_error
- **Purpose**: Stop workflow and trigger error
- **Properties**: 
  - Error Message (required, text)
  - Error Code (text, optional)
- **When to use**: Validation failures, business rule violations, controlled termination

### 2.9 switch
- **Purpose**: Multiple case branching (switch/case)
- **Properties**: 
  - Expression (required, text): Value to match, e.g., "{{input.status}}"
  - Cases (JSON): Array of {"value": "...", "label": "..."}
- **When to use**: Multiple conditional paths, switch-like logic
- **Note**: Connect one output edge per case

### 2.10 wait
- **Purpose**: Pause execution for duration
- **Properties**: 
  - Duration (ms) (required, number, default: 1000)
- **When to use**: Rate limiting, delays between operations, waiting

---

## 3. DATA MANIPULATION NODES (16 nodes)
**Purpose**: Transform and manipulate data

### 3.1 aggregate
- **Purpose**: Aggregate operations on arrays (sum, avg, count, min, max)
- **Properties**: 
  - Operation (required, select): "sum", "avg", "count", "min", "max" (default: "sum")
  - Field (optional, text): Field name to aggregate (leave empty for direct aggregation)
  - Group By (optional, text): Field to group by before aggregating
- **When to use**: Calculate totals, averages, counts, find min/max values

### 3.2 csv_processor
- **Purpose**: Parse CSV data into structured format
- **Properties**: 
  - Delimiter (text, default: ",")
  - Has Header Row (boolean, default: true)
- **When to use**: Parse CSV files, convert CSV to JSON arrays/objects

### 3.3 edit_fields
- **Purpose**: Multiple field operations (set, delete, rename) in one node
- **Properties**: 
  - Operations (required, JSON): Array of operations [{"operation": "set", "field": "...", "value": "..."}, {"operation": "delete", "field": "..."}, {"operation": "rename", "field": "...", "newName": "..."}]
- **When to use**: Complex field transformations, multiple operations at once

### 3.4 execute_command
- **Purpose**: Execute system commands (⚠️ SECURITY WARNING: Disabled by default)
- **Properties**: 
  - Command (required, text)
  - Enable Execution (boolean, default: false, required: true)
  - Timeout (ms) (number, default: 30000)
- **When to use**: System administration (use with extreme caution, prefer JavaScript node)

### 3.5 function
- **Purpose**: Dataset-level JavaScript code execution
- **Properties**: 
  - Function Code (required, textarea): JavaScript code (receives: input, data)
  - Timeout (ms) (number, default: 10000)
- **When to use**: Complex dataset transformations, operations on entire dataset

### 3.6 function_item
- **Purpose**: Per-item JavaScript code execution (for arrays)
- **Properties**: 
  - Function Code (required, textarea): JavaScript code (receives: item, index, input)
  - Timeout (ms) (number, default: 5000)
- **When to use**: Transform each item in array, item-level processing

### 3.7 item_lists
- **Purpose**: Convert object to key-value list array
- **Properties**: None
- **When to use**: Iterate over object properties, convert object to array

### 3.8 javascript
- **Purpose**: Run custom JavaScript code (most flexible)
- **Properties**: 
  - JavaScript Code (required, textarea): JavaScript code (has access to input)
  - Timeout (ms) (number, default: 5000)
- **When to use**: Complex transformations, calculations, validations, custom logic

### 3.9 json_parser
- **Purpose**: Parse/extract data from JSON using JSONPath
- **Properties**: 
  - JSONPath Expression (text): e.g., "$.data.items[*]", "$.users[0].name", "$..email"
- **When to use**: Extract nested data from JSON, parse complex JSON structures

### 3.10 limit
- **Purpose**: Limit array size (keep first N items)
- **Properties**: 
  - Limit (required, number, default: 10)
- **When to use**: Pagination, sampling, limiting large datasets

### 3.11 merge_data
- **Purpose**: Combine multiple inputs (data-focused)
- **Properties**: 
  - Mode (select): "merge" (merge objects), "append" (append to array), "concat" (concatenate arrays, default: "merge")
- **When to use**: Combine data from multiple paths, merge parallel outputs

### 3.12 rename_keys
- **Purpose**: Rename object keys based on mapping
- **Properties**: 
  - Key Mappings (required, JSON): {"oldKey": "newKey", ...}
- **When to use**: API compatibility, data normalization, field renaming

### 3.13 set
- **Purpose**: Set/update field values in objects
- **Properties**: 
  - Fields (required, JSON): {"fieldName": "value", ...} (supports templates)
- **When to use**: Add/update fields, data enrichment, value transformation

### 3.14 set_variable
- **Purpose**: Store value in workflow-scoped variable
- **Properties**: 
  - Variable Name (required, text): e.g., "userId"
  - Value (required, textarea): Value to store (supports templates)
- **When to use**: Store intermediate values, share data across nodes
- **Access**: Use {{variables.variableName}} in subsequent nodes

### 3.15 sort
- **Purpose**: Sort array items by field or directly
- **Properties**: 
  - Field (optional, text): Field name to sort by (leave empty for direct sort)
  - Direction (select): "asc" (default), "desc"
  - Type (select): "auto" (default), "string", "number", "date"
- **When to use**: Sort arrays, order data by field

### 3.16 text_formatter
- **Purpose**: Format text with template variables
- **Properties**: 
  - Template (required, textarea): Text with {{variable}} placeholders
- **When to use**: Generate emails, messages, reports, formatted output
- **Example**: "Hello {{input.name}}, your order #{{input.orderId}} has been shipped!"

---

## 4. DATABASE NODES (11 nodes)
**Purpose**: Database operations and queries

### 4.1 database_read ⭐ (Recommended for Supabase)
- **Purpose**: Read from Supabase database tables
- **Properties**: 
  - Table Name (required, text)
  - Columns (text, default: "*")
  - Filters (JSON): {"column": "value"}
  - Limit (number, default: 100)
  - Order By (text)
  - Ascending (boolean, default: false)
- **When to use**: Read data from Supabase tables (fully integrated)

### 4.2 database_write ⭐ (Recommended for Supabase)
- **Purpose**: Write to Supabase database tables
- **Properties**: 
  - Table Name (required, text)
  - Operation (select): "insert", "update", "upsert", "delete" (default: "insert")
  - Data Template (JSON): {"column": "value"} (supports templates)
  - Match Column (text): For update/upsert operations
- **When to use**: Insert/update/delete data in Supabase tables (fully integrated)

### 4.3 supabase ⭐ (Recommended for Supabase)
- **Purpose**: Query Supabase database (optimized for Supabase)
- **Properties**: Same as postgresql (Operation: "select" or "query", Table Name, SQL Query, Filters, Limit, Order By, Ascending)
- **When to use**: Supabase projects (uses Supabase connection automatically)

### 4.4 postgresql
- **Purpose**: Advanced PostgreSQL database operations
- **Properties**: Operation ("select" or "query"), Table Name (for select), SQL Query (for query), Filters, Limit, Order By, Ascending
- **When to use**: Complex PostgreSQL queries, raw SQL

[Additional database nodes: mysql, mongodb, redis, mssql, sqlite, snowflake, timescaledb]

---

## 5. HTTP & API NODES (3 nodes)
**Purpose**: HTTP requests and API integrations

### 5.1 http_request ⭐
- **Purpose**: Make HTTP API calls
- **Properties**: URL (required), Method (GET, POST, PUT, PATCH, DELETE, default: GET), Headers (JSON), Body (JSON, for POST/PUT/PATCH), Timeout (ms, default: 30000)
- **When to use**: External API calls, REST API integrations
- **⚠️ IMPORTANT**: Returns data DIRECTLY at root level (not in \`input.body\`), use \`{{input.field}}\` not \`{{input.body.field}}\`

### 5.2 graphql
- **Purpose**: Execute GraphQL queries/mutations
- **Properties**: GraphQL Endpoint (required), Query (required, textarea), Operation Name (text), Variables (JSON), Headers (JSON), Timeout (ms)
- **When to use**: GraphQL API integrations

### 5.3 respond_to_webhook
- **Purpose**: Send custom HTTP response to webhook caller
- **Properties**: Status Code (required, number, default: 200), Response Body (JSON), Custom Headers (JSON)
- **When to use**: Custom webhook responses, return status codes and data

---

## 6. COMMUNICATION NODES (9 nodes)
**Purpose**: Send messages and notifications

### 6.1 http_post
- **Purpose**: Send HTTP POST requests (for webhooks/APIs)
- **Properties**: URL (required), Headers (JSON), Body Template (textarea, supports templates)
- **When to use**: Trigger external webhooks, send data to APIs

### 6.2 slack_message ⭐
- **Purpose**: Send rich-formatted Slack messages
- **Properties**: Webhook URL (required), Channel (text), Bot Name (text), Icon Emoji (text), Message (required, textarea), Blocks (JSON, optional)
- **When to use**: Slack notifications, alerts, rich formatting

### 6.3 slack_webhook
- **Purpose**: Simple Slack webhook (simpler than slack_message)
- **Properties**: Webhook URL (required), Message Text (required, textarea)
- **When to use**: Simple Slack notifications

### 6.4 discord_webhook
- **Purpose**: Send Discord messages
- **Properties**: Webhook URL (required), Message (required, textarea), Username (text), Avatar URL (text)
- **When to use**: Discord notifications

[Additional communication nodes: microsoft_teams, telegram, whatsapp_cloud, twilio, log_output]

---

## 7. AI & ML NODES (15 nodes)
**Purpose**: AI-powered operations and machine learning capabilities

### 7.1 openai_gpt ⭐
- **Purpose**: Process with OpenAI GPT models (GPT-4o, GPT-4o Mini, GPT-4 Turbo)
- **Properties**: 
  - API Key (required, text): OpenAI API key (starts with \`sk-\`)
  - Model (select): GPT-4o (default), GPT-4o Mini, GPT-4 Turbo
  - System Prompt (required, textarea): System instructions
  - Temperature (number, default: 0.7): Response randomness (0-2)
  - Memory (number, default: 10): Conversation turns to remember
- **When to use**: Text generation, conversations, AI processing with OpenAI models

[Additional AI nodes: anthropic_claude, google_gemini, azure_openai, hugging_face, cohere, ollama, text_summarizer, sentiment_analyzer, memory, llm_chain, ai_agent, chat_model, embeddings, vector_store]

---

## 8. FILE & STORAGE NODES (9 nodes)
**Purpose**: File operations and cloud storage

### 8.1 read_binary_file ⭐
- **Purpose**: Read files from local filesystem
- **Properties**: 
  - File Path (required, text): Path to file (supports template variables, e.g., {{input.path}})
  - Max Size (bytes) (number, default: 10485760): Maximum file size in bytes (10MB default)
- **When to use**: Reading configuration files, data files, uploaded files
- **Returns**: File content as base64-encoded string or text

### 8.2 write_binary_file ⭐
- **Purpose**: Write files to local filesystem
- **Properties**: 
  - File Path (required, text): Path where file should be written
  - Content (Base64) (required, textarea): File content as base64-encoded string
- **When to use**: Saving data, generating reports, creating temporary files

[Additional storage nodes: dropbox, onedrive, box, aws_s3, ftp, sftp, minio]

---

## 9. GOOGLE NODES (8 nodes)
**Purpose**: Google Workspace and Cloud integrations

**Note**: All Google nodes require OAuth2 authentication.

### 9.1 google_gmail ⭐
- **Purpose**: Send and search Gmail messages
- **Properties**: 
  - Operation (required, select): "send" (default - Send Email), "list" (List Messages), "get" (Get Message), "search" (Search Messages)
  - To (text): Recipient email address (required for send, supports templates)
  - Subject (text): Email subject (required for send, supports templates)
  - Body (textarea): Email body content (required for send, supports HTML and templates)
  - Message ID (text): Gmail message ID (required for get)
  - Search Query (text): Gmail search query (for list/search)
- **When to use**: Sending emails, listing/searching messages, getting message details

[Additional Google nodes: google_sheets, google_drive, google_calendar, google_contacts, google_doc, google_tasks, google_bigquery]

---

## 10. CRM NODES (8 nodes)
**Purpose**: Customer Relationship Management and marketing integrations

### 10.1 hubspot
- **Purpose**: HubSpot CRM operations (contacts, companies, deals, tickets, products, etc.)
- **Properties**: 
  - Authentication Type (required, select): "apikey" (default - API Key), "oauth2" (OAuth2 Access Token)
  - API Key (text): HubSpot API key (required if using API Key authentication)
  - OAuth2 Access Token (text): OAuth2 access token (required if using OAuth2 authentication)
  - Resource (required, select): Contact (default), Company, Deal, Ticket, Product, Line Item, Quote, Call, Email, Meeting, Note, Task, Owner, Pipeline
  - Operation (required, select): "get" (default - Get), "getMany" (Get Many), "create" (Create), "update" (Update), "delete" (Delete), "search" (Search), "batchCreate" (Batch Create), "batchUpdate" (Batch Update), "batchDelete" (Batch Delete)
  - Resource ID (text): Resource ID (required for get, update, delete)
  - Properties (JSON): Resource properties (required for create/update)
- **When to use**: Comprehensive CRM operations, batch processing, HubSpot integrations

[Additional CRM nodes: salesforce, zoho_crm, pipedrive, freshdesk, intercom, mailchimp, activecampaign]

---

## 11. DEVOPS NODES (8 nodes)
**Purpose**: Development operations and infrastructure management

### 11.1 github ⭐
- **Purpose**: GitHub API integration (repositories, issues, pull requests, branches, commits, releases, workflows)
- **Properties**: 
  - GitHub Token (required, text): GitHub personal access token (starts with \`ghp_\`)
  - Operation (required, select): "get_repo" (default - Get Repository), "list_repos" (List Repositories), "create_issue" (Create Issue), "update_issue" (Update Issue), "close_issue" (Close Issue), "list_issues" (List Issues), "get_issue" (Get Issue), "add_issue_comment" (Add Issue Comment), "create_pr" (Create Pull Request), "update_pr" (Update Pull Request), "merge_pr" (Merge Pull Request), "list_prs" (List Pull Requests), "get_pr" (Get Pull Request), "add_pr_comment" (Add PR Comment), "create_branch" (Create Branch), "list_branches" (List Branches), "get_branch" (Get Branch), "delete_branch" (Delete Branch), "create_commit" (Create Commit), "list_commits" (List Commits), "get_commit" (Get Commit), "create_release" (Create Release), "list_releases" (List Releases), "get_release" (Get Release), "get_workflow_runs" (Get Workflow Runs), "trigger_workflow" (Trigger Workflow), "list_contributors" (List Contributors)
  - Owner/Organization (text): GitHub username or organization
  - Repository (text): Repository name
  - Title (text): Issue/PR title (required for create_issue, create_pr)
  - Body (textarea): Issue/PR description (required for create_issue, create_pr)
- **When to use**: GitHub automation, repository management, CI/CD workflows, issue/PR management

[Additional DevOps nodes: gitlab, bitbucket, jenkins, docker, kubernetes, pagerduty, datadog]

---

## 12. E-COMMERCE NODES (5 nodes)
**Purpose**: E-commerce platform and payment processing integrations

### 12.1 shopify
- **Purpose**: Shopify e-commerce operations (products, orders, customers, inventory)
- **Properties**: 
  - Operation (required, select): "get_product" (default - Get Product), "list_products" (List Products), "create_product" (Create Product), "update_product" (Update Product), "get_order" (Get Order), "list_orders" (List Orders), "create_order" (Create Order), "get_customer" (Get Customer), "list_customers" (List Customers)
  - Shop Domain (required, text): Shopify store domain (e.g., "your-shop.myshopify.com", do NOT include "https://" or "www")
  - Access Token (required, text): Shopify Admin API access token (starts with \`shpat_\`)
  - Product ID (text): Shopify product ID (required for get_product, update_product)
  - Order ID (text): Shopify order ID (required for get_order)
  - Customer ID (text): Shopify customer ID (required for get_customer)
  - Data (JSON): Product/Order/Customer data (required for create/update)
- **When to use**: Shopify store management, product/order/customer management

[Additional e-commerce nodes: woocommerce, stripe, paypal, bigcommerce]

---

## 13. ANALYTICS NODES (4 nodes)
**Purpose**: Data analytics and event tracking integrations

### 13.1 google_analytics
- **Purpose**: Google Analytics (GA4) data and reporting (retrieve reports, list properties, track events)
- **Properties**: 
  - Operation (required, select): "get_report" (default - Get Report), "list_properties" (List Properties), "track_event" (Track Event)
  - Access Token (required, text): Google Analytics access token (OAuth2 access token or Service Account token)
  - Property ID (text): Google Analytics property ID (format: "properties/123456789", required for get_report)
  - Date Ranges (JSON): Date range array (required for get_report)
  - Dimensions (JSON): Dimension array (required for get_report)
  - Metrics (JSON): Metric array (required for get_report)
- **When to use**: Web and app analytics automation, event tracking, report generation

[Additional analytics nodes: mixpanel, segment, amplitude]

---

## SUMMARY

**Total Nodes**: 89+ nodes across 17 categories

**Most Common Categories**:
1. **Triggers** (8 nodes) - Start workflows
2. **Logic** (10 nodes) - Control flow
3. **Data** (16+ nodes) - Transform data
4. **Database** (11 nodes) - Database operations (⭐ Use database_read/write for Supabase)
5. **HTTP & API** (3 nodes) - API calls (⭐ http_request most common)
6. **Communication** (9 nodes) - Send messages
7. **AI & ML** (15 nodes) - AI processing
8. **Google** (8 nodes) - Google services (require OAuth)
9. **Storage** (10 nodes) - File operations
10. **CRM** (8 nodes) - CRM platforms
11. **DevOps** (8 nodes) - Development tools
12. **E-commerce** (5 nodes) - E-commerce platforms
13. **Analytics** (4 nodes) - Analytics platforms

**Key Patterns**:
- Most nodes require API keys or OAuth tokens
- Template variables use \`{{input.field}}\` syntax
- Webhook data: \`{{input.body.field}}\`, Form data: \`{{input.data.field}}\`
- Database nodes for Supabase: prefer \`database_read\`, \`database_write\`, \`supabase\`
- HTTP Request returns data directly (not in \`input.body\`)
`;

