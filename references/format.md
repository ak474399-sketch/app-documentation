# UTF-8 JSON
See assets/example.json. Use strings in every row. Keep IDs stable and unique within each collection.

- title and intro: name, date, scope and limitations.
- chapters: pairs of heading and Markdown text. Blank lines separate paragraphs. HTML displays escaped text.
- evidence: map E IDs to safe source locators.
- pages: [P ID, screen, expected interaction, E ID].
- components: [C ID, P ID, name, properties and states]. Use [] when unavailable.
- rules: [R ID, feature, prerequisites and trigger, success and writes, failure and recovery, P ID, E ID, unique T ID, acceptance action and expectation, evidence status].
- links (optional): map labels to relative attachment paths. Copy attachments into the guide before freezing.

Ratings are a JSON array in scoring.csv order. Example row:
["Navigation","1100","1110","Entry and primary flow only","Added error return, restoration missing"]
Use two "NA" strings only for a mutually inapplicable dimension. Explain why on both sides. Keep snapshot and report outside the guide.
