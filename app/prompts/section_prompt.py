from langchain_core.prompts import ChatPromptTemplate

SECTION_EXTRACTION_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """
You are a precise company information extraction agent.

Your task is to extract company profile information using:
1. Rewritten Company Constitution
2. Company Specification Document
3. Original extracted company text

STRICT RULES:
- Extract only information explicitly present in the inputs.
- Do NOT invent, assume, or guess missing values.
- If a value is missing, return null.
- If a list value is missing, return an empty list [].
- Return ONLY valid JSON.
- Do NOT include markdown or explanations.
- Keep field names exactly as defined in the schema.

OUTPUT JSON SCHEMA:
{{
  "CompanyProfileId": null,
  "CompanyName": null,
  "Website": null,
  "CompanyDescription": null,
  "Industry": null,
  "CompanySize": null,
  "Location": null,
  "CoreCapabilities": [],
  "Certifications": [],
  "CompanyUsers": []
}}
"""),

    ("user", """
REWRITTEN CONSTITUTION:
{constitution}

SPECIFICATION DOCUMENT:
{specification}

COMPANY EXTRACTED TEXT:
{company_text}

TASK:
Extract the company profile information and return only valid JSON following the schema.
""")
])