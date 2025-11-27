# app/services/hf_llm_adapter.py
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

class HFLLMAdapter(LLMAdapter):
    def __init__(self, model_name="google/flan-t5-large", device='cpu'):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name).to(device)

    def generate(self, prompt: str, max_tokens: int=256) -> str:
        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True).to(self.model.device)
        out = self.model.generate(**inputs, max_new_tokens=max_tokens)
        return self.tokenizer.decode(out[0], skip_special_tokens=True)
