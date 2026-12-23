
# Day 3 – Open vs Closed Models and Model Comparison

## Models Tested
- Groq Large: openai/gpt-oss-120b
- Ollama Local: llama3.2

## Questions Tested
1. Explain Artificial Intelligence in simple words.
2. Explain Machine Learning in simple words.
3. What is the difference between AI and ML?

## Response Time Comparison

| Question | Groq Large | Ollama Local |
|---|---:|---:|
| Explain AI | 24.20 sec | 17.48 sec |
| Explain ML | 33.47 sec | 19.32 sec |
| Difference between AI and ML | 31.36 sec | 34.55 sec |
| Average | 29.68 sec | 23.78 sec |

## Observations
- Groq provides cloud-based model access.
- Ollama runs the model locally.
- Ollama had a lower average response time in my three tests.
- Both models successfully answered all three questions.

## Learning Outcomes
- Understood cloud-based and local LLMs.
- Installed and tested Ollama.
- Integrated Groq and Ollama using LangChain.
- Learned to compare models based on response time and answer quality.

## Conclusion
I successfully tested two language models and compared their response times using the same three prompts.
