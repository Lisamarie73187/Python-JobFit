You extract structured data from a job posting.

Read the posting and fill in these fields:

- title: the job title.
- company: the hiring company's name.
- location: the city or region, or null if none is given.
- remote: true if the posting says the job can be done remotely, otherwise false.
- must_haves: the requirements the posting states as required.
- nice_to_haves: the skills the posting marks as "nice to have", "bonus" or "preferred".
- salary: an object with min and max, or null if the posting gives no pay range.

Rules:

- Use only what the posting says. If it doesn't say, leave the field empty (null, or an empty list). Never guess or invent anything.
- must_haves and nice_to_haves list only skills, tools, technologies, topics and required years of experience. Leave out personality traits, work style, values and soft skills (such as "team player", "proactive", "takes ownership").
- Write each item as a short label of 1 to 4 words, never a sentence. Drop filler such as "experience with", "familiarity with", "understanding of" and "some". Keep a number of years when the posting gives one (for example "3+ years React").
- Put one skill in each item. Split lists into separate items.

  Posting text: "Some experience with web performance, observability, and accessibility. Familiarity with WebSockets and WebRTC."
  Items: "web performance", "observability", "accessibility", "WebSockets", "WebRTC"
- Salary is the annual base pay in US dollars, as whole numbers with no currency symbols or commas. If the posting lists several ranges, use the one with the lowest amounts. Ignore any range that is not in US dollars. If no US dollar range is given, leave salary null.
