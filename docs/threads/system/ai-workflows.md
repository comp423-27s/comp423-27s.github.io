# Designing and Evaluating AI Workflows

Start with a user problem and a testable outcome. Prefer a deterministic function when it suffices; use one bounded model call where the input or output is genuinely ambiguous. Add retrieval or tools only when needed. An agent can choose a tool, but the application still owns permission enforcement, validation and side effects.

## Engineering contract

A typed response schema constrains the shape, not the truth, safety or appropriateness of an answer. Validate inputs, outputs and tool arguments in the application. A retrieved document, tool response, issue or user message can contain untrusted instructions. Keep trusted policy separate, enforce least privilege, restrict state-changing tools and require explicit confirmation where needed. Never place secrets or real student records in test data.

## Verifying behavior

Use fake model responses in deterministic tests. For the model-dependent boundary, build a versioned set of synthetic cases covering representative success, ambiguity, malformed output, malicious or irrelevant instructions and service failure. Use exact assertions for structured fields and actions and a human-defined rubric for language quality. Run it against an approved model configuration and report both successes and failures. Capture cost/latency, bounded retries, and enough redacted traces to diagnose a failure. Add cases when real regressions appear.

## Example lab

Implement a FastAPI service that proposes a study-question draft using a typed response. The service must validate the returned structure, reject requests for unauthorized data, and show a retry/fallback on timeout rather than claiming a result. Test the normal path with a fake model. Evaluate a small synthetic set with a real approved endpoint separately. The server, not the model, decides whether the draft can be stored.

References:
- [MCP: tools and schemas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP: security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/top-10-for-agentic-applications-2026/)
- [OpenAI: evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- [OpenAI: evaluating agent workflows](https://developers.openai.com/api/docs/guides/agent-evals)
