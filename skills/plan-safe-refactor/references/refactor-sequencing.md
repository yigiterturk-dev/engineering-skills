# Refactor sequencing

Each stage should be independently deployable or explicitly non-deployable, behavior-preserving, reviewable, observable, and reversible.

Typical sequence:

1. characterize current behavior;
2. introduce stable seam or adapter;
3. migrate one caller/path;
4. compare outputs or shadow safely;
5. migrate remaining consumers;
6. remove compatibility layer after evidence;
7. clean up and update architecture records.

Do not combine schema contraction, API breakage, dependency upgrade, and structural rewrite into one rollback unit without a compelling constraint.
