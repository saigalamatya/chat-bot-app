from huggingface_hub import InferenceClient
import gradio as gr

# Returns a list of models to select from
def model_selector():
    return [
        {
            "label": "Mistral-7B-Instruct-v0.3",
            "value": InferenceClient("mistralai/Mistral-7B-Instruct-v0.3")
        }, 
        {
            "label": "Llama-3.1-8B-Instruct",
            "value": InferenceClient("meta-llama/Llama-3.1-8B-Instruct")
        },
        {
            "label": "DeepSeek-V3.2-Exp",
            "value": InferenceClient("deepseek-ai/DeepSeek-V3.2-Exp")
        },
                {
            "label": "Qwen3-Next-80B-A3B-Instruct",
            "value": InferenceClient("Qwen/Qwen3-Next-80B-A3B-Instruct")
        }
    ]

# Runs the chat with selected model
def run_chat(selected_model, input_text, chat_history):
    models = model_selector()
    client = next(model["value"] for model in models if model["label"] == selected_model)

    # Add user message to history
    chat_history = chat_history or []
    chat_history.append(("You", input_text))

    messages = [
        # {"role": "system", "content": ""},
        {"role": "user", "content": input_text}
    ]

    # Get model response
    response = client.chat_completion(messages=messages, max_tokens=200)
    reply = response.choices[0].message["content"]

    # Add model response to history
    chat_history.append((selected_model, reply))
    return chat_history, ""

# Clears the chat history and input box
def reset_chat_on_model_change(selected_model):
    return [], ""  # clear chat history and input box

# Gradio interface for Chatbot
with gr.Blocks() as demo:
    model_dropdown = gr.Dropdown([model["label"] for model in model_selector()], label="Models")
    chatbot = gr.Chatbot()
    user_input = gr.Textbox(label="Your Message")
    submit_btn = gr.Button("Send")

    # Reset chat history when model changes
    model_dropdown.change(
        reset_chat_on_model_change,
        inputs=[model_dropdown],
        outputs=[chatbot, user_input]
    )

    # Trigger send on Enter key press
    user_input.submit(
        run_chat,
        inputs=[model_dropdown, user_input, chatbot],
        outputs=[chatbot, user_input]
    )

    submit_btn.click(
        run_chat,
        inputs=[model_dropdown, user_input, chatbot],
        outputs=[chatbot, user_input]  # <-- returning textbox clears it
    )

demo.launch()