from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Using BioGPT or GPT-4 Med equivalent (if using OpenAI API, replace with API calls)
MODEL_NAME = "microsoft/BioGPT-Large"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

chat_history = None

def generate_response(user_input, context_symptoms=None):
    """
    Generates human-like response using the AI model.
    context_symptoms: list of extracted symptoms to guide response
    """
    global chat_history
    prompt = user_input
    if context_symptoms:
        prompt = f"Symptoms reported: {', '.join(context_symptoms)}. Question: {user_input}"

    new_input_ids = tokenizer.encode(prompt + tokenizer.eos_token, return_tensors='pt')
    bot_input_ids = torch.cat([chat_history, new_input_ids], dim=-1) if chat_history is not None else new_input_ids
    chat_history = model.generate(bot_input_ids, max_length=500, pad_token_id=tokenizer.eos_token_id)
    response = tokenizer.decode(chat_history[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)
    return response
