# Decision handoff

Actor: PMP Decision Router

Result: advisory route to human_review.

Evidence: decision.json; input hashes recorded there.

Errors: missing_api_key

Next action: Human reviewer: resolve evaluation errors or fallback reasons in decision.json, then review the original next action in INPUT.md.

Authority: preserve INPUT.md constraints. No hidden model identity, independent session, or downstream execution is proven.
