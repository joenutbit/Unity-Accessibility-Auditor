from anthropic import Anthropic


class ClaudeClient:
    """Thin Anthropic client wrapper for running single prompts."""

    def __init__(self, api_key: str) -> None:
        self._client = Anthropic(api_key=api_key)

    def run_prompt(self, prompt: str) -> str:
        """
        Submit a single prompt to Claude and return plain-text output.
        """
        response = self._client.messages.create(
            model="claude-3-5-sonnet-latest",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}],
        )

        text_chunks: list[str] = []
        for block in response.content:
            block_text = getattr(block, "text", None)
            if block_text:
                text_chunks.append(block_text)

        return "\n".join(text_chunks).strip()
