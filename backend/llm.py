from config import PROVIDER, OPENAI_API_KEY, GEMINI_API_KEY, require_keys

require_keys()

if PROVIDER == "gemini":
	import google.generativeai as genai
	genai.configure(api_key=GEMINI_API_KEY)
	MODEL_NAME = "gemini-1.5-flash"

	def generate_answer(messages):
		"""Generate answer using Google Gemini with optional system instruction."""
		system_instruction = None
		turns = []
		for m in messages:
			role = m.get("role", "user")
			content = m.get("content", "")
			if role == "system" and system_instruction is None:
				system_instruction = content
			else:
				turns.append(f"{role.upper()}: {content}")

		model = genai.GenerativeModel(model_name=MODEL_NAME, system_instruction=system_instruction or "")
		resp = model.generate_content("\n".join(turns))
		return (getattr(resp, "text", "") or "").strip()
else:
	from openai import OpenAI
	client = OpenAI(api_key=OPENAI_API_KEY)

	def generate_answer(messages):
		"""Generate answer from OpenAI Chat Completions."""
		response = client.chat.completions.create(
			model="gpt-4o-mini",
			messages=messages,
			temperature=0.1
		)
		return response.choices[0].message.content.strip()
