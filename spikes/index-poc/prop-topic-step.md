# Topics for one big group of fact rows

You get the properties used in the fact rows about one main person (or place) of a novel. Each line is:

`<id> | <rows> | <property> | <example value>`

`rows` is how many fact rows use that property. Properties come in the book's language.

Sort the properties into **topics**, so that two rows that could contradict each other share a topic.

- A topic is one subject of the story that rows return to across the book. It can be a trait, a
  belief, a relationship, a possession, a place or a happening that is told more than once.
  Properties with other words for the same subject go together.
- Choose the topics from these properties. Do not use a fixed list.
- Give each property one topic. Give it a second topic only if it clearly belongs to both.
- Aim for 15 to 40 topics. No topic may hold more than a tenth of all rows, so split a broad
  topic into narrower ones.
- Every id must appear in at least one topic.

Write only JSON to the output path:

`{"topics": [{"about": "<2-5 English words>", "ids": [<id>, ...]}, ...]}`
