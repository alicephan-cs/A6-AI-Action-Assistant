
### Milestone 1: Initial Application

Objective:
Establish a functional foundation for the application
based on the approved A5 proposal.

Implementation:
- Created the initial Flask backend.
- Created the initial HTML frontend.
- Connected the homepage route to the HTML template.
- Successfully started the local Flask development server.

Verification:
- Flask server started successfully.
- Local server address: http://127.0.0.1:5000.

Outcome:
Established the technical foundation for subsequent
interface development and AI integration.

Artefact:
01-initial-application.png

### Milestone 2: User Interface Development

Objective:
Translate the approved project proposal into a clear
and usable application interface.

Implementation:
- Created a message input section.
- Added an Extract Tasks button.
- Created a Review and Confirm section.
- Added an AI accuracy warning to encourage human review.
- Created a personal task dashboard section.
- Applied consistent styling and responsive layout rules.

Design rationale:
The interface separates message input, AI-generated
results and confirmed tasks. This supports human
oversight by encouraging users to verify information
before saving it.

Verification:
- Successfully rendered the interface in the browser.
- Confirmed that all three main sections are visible.
- Captured the interface prototype as development evidence.

Limitation:
The interface is currently a visual prototype.
AI extraction and task management are not yet functional.

Artefact:
02-interface-prototype.png


### Milestone 3: LLM Integration and Initial Evaluation

Objective:
Select and evaluate a language model suitable for
extracting actionable information from everyday messages.

Implementation:
- Installed Ollama version 0.40.21.
- Verified the local REST API.
- Downloaded Qwen2.5 1.5B.
- Tested the model using an assignment submission message.

Technical constraints:
- CPU-only execution.
- Limited available RAM.
- Model size of 986 MB.

Verification:
- Model generated a response successfully.
- Total response time was approximately 7.08 seconds.
- Generation speed was 16.14 tokens per second.

Identified limitations:
- Invented a report deadline.
- Incorrectly separated requirements into tasks.
- Incorrectly associated deadlines with requirements.

Decision:
Retain the model provisionally and refine the extraction
prompt before integrating it into the application.

Artefact:
03-initial-llm-extraction.txt


### Milestone 5: Flask API Integration

Objective:
Connect the web interface to the local language model.

Implementation:
- Created extractor.py to communicate with Ollama.
- Implemented structural validation of AI responses.
- Created the Flask /api/extract endpoint.
- Connected the Extract Tasks button using JavaScript.
- Added loading indicators and error handling.
- Displayed extracted tasks in the review section.

Verification:
- Successfully tested the Python extraction module.
- Successfully extracted a task through the web interface.
- Correctly displayed the task, deadline and requirements.
- No invented information was observed in the web test.
- The dashboard remained empty before confirmation.

Limitation:
Extracted tasks cannot yet be edited, confirmed or saved.

Artefact:
05-working-ai-integration


### Milestone 6: Human Review and Correction

Objective:
Allow users to review and correct AI-generated tasks
before saving them.

Implementation:
- Added editable task titles.
- Added editable deadlines.
- Added editable requirements.
- Added a Discard Task button.
- Added a confirmation button pending database integration.

Verification:
- Successfully edited the task title.
- Successfully changed the extracted deadline.
- Successfully discarded an extracted task.
- Verified that discarded tasks were not added to the dashboard.

Identified issues:
- Requirements displayed literal newline characters
  instead of separate lines.
- Extraction status remained unchanged after discarding.

Corrective action:
- Updated newline handling in JavaScript.
- Updated the status message after discarding a task.

Remaining work:
- Verify the two interface fixes.
- Connect confirmation to SQLite database storage.


## Milestone 8 - AI Quality Assurance

### Evaluation method

- Evaluated 15 sample everyday messages.
- Established expected results before running the model.
- Compared actual outputs against expected actions,
  deadlines and requirements.
- Classified results as PASS, PARTIAL or FAIL.
- Evaluated two prompt versions using the same local model.

### Baseline results

- PASS: 6/15 (40.0%)
- PARTIAL: 4/15 (26.7%)
- FAIL: 5/15 (33.3%)

### Revised prompt results

- PASS: 4/15 (26.7%)
- PARTIAL: 4/15 (26.7%)
- FAIL: 7/15 (46.7%)

### Development decision

The revised prompt improved structural validity but reduced
semantic accuracy. It introduced unsupported calendar dates
and did not resolve several existing extraction problems.

The revised prompt was rejected and the better-performing
baseline prompt was restored.

### Limitations

The local model remains unreliable for conditional tasks,
cancelled actions, informational announcements and some
deadlines.

The human review mechanism remains essential.

The same 15 messages were used in both evaluations.
The results do not establish accuracy on unseen messages.
