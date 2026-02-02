import json
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from prompts import PROMPT_QUALITY_TEMPLATE


class PromptQualityScorer:
    def __init__(self, model="gpt-4o-mini", temperature=0):
        self.llm = ChatOpenAI(model=model, temperature=temperature)
        self.chain = LLMChain(
            llm=self.llm,
            prompt=PROMPT_QUALITY_TEMPLATE
        )

    def score_prompt(self, prompt: str) -> dict:
        response = self.chain.run(prompt=prompt)

        try:
            return json.loads(response)
        except json.JSONDecodeError:
            raise ValueError("LLM output was not valid JSON")
