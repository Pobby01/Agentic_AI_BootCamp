from langchain.prompts import PromptTemplate

PROMPT_QUALITY_TEMPLATE = PromptTemplate(
    input_variables=["prompt"],
    template="""
You are an expert AI prompt engineer.

Evaluate the following user prompt based on the criteria below.
Give a score from 0 to 10 for each criterion and a brief justification.

Prompt:
"{prompt}"

Evaluation Criteria:
1. Clarity – Is the goal clear and easy to understand?
2. Specificity & Details – Are sufficient details and requirements provided?
3. Context – Is background, audience, or use case mentioned?
4. Output Format & Constraints – Is output format, tone, or length specified?
5. Persona Defined – Is a role or persona assigned to the AI?

Return your response strictly in the following JSON format:

{{
  "clarity": {{ "score": X, "reason": "..." }},
  "specificity": {{ "score": X, "reason": "..." }},
  "context": {{ "score": X, "reason": "..." }},
  "output_constraints": {{ "score": X, "reason": "..." }},
  "persona": {{ "score": X, "reason": "..." }},
  "final_score": X,
  "summary": "...",
  "suggestions": ["...", "...", "..."]
}}
"""
)
