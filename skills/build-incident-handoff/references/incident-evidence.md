# Incident evidence states

- **Observed:** directly supported by telemetry, logs, user reports, or command output.
- **Changed:** a known deployment, configuration, traffic, or dependency event.
- **Action:** an operator intervention with actor, time, and result.
- **Hypothesis:** plausible explanation with supporting and contradicting evidence.
- **Unknown:** decision-relevant information not yet available.

Use one timezone and preserve source timestamps. Never omit failed actions; they prevent repetition. Redact credentials, personal data, customer payloads, and unnecessary infrastructure identifiers.
