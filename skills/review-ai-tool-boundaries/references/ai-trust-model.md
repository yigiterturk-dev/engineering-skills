# AI trust model

Separate:

- trusted system policy;
- user intent and authorization;
- untrusted retrieved/page/file/tool content;
- model proposals;
- validated tool arguments;
- external side effects and data egress;
- durable memory.

The model does not grant authority. Scope credentials and tools outside the prompt, validate arguments deterministically, confirm consequential actions at action time, constrain destinations, and treat tool output as untrusted input. Memory writes need provenance and poisoning controls. Logs need redaction without losing accountability.
