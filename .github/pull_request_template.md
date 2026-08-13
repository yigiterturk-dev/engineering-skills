## What changed

Describe the workflow, scanner, reference, fixture, or documentation change.

## Evidence

- [ ] I added or updated a focused fixture for behavior changes.
- [ ] `python3 -m unittest discover -s tests -v` passes.
- [ ] Every affected skill passes `tests/validate_skill.py`.
- [ ] Scanner findings are described as candidates unless complete control flow proves otherwise.
- [ ] No credentials, client code, customer data, private URLs, or internal logs are included.

## False-positive and compatibility notes

Explain what must not match, supported Python versions, and any known limitations.
