"""ollama_client.py

Client functions to interact with the Ollama API for text generation.
"""

from __future__ import annotations

import json
import requests


def build_lfm2_chat(system_prompt: str, user_text: str) -> str:
    """
    Formats the prompt for LFM2 (or similar models) using standard tokens.
    
    Args:
        system_prompt (str): The system instructions.
        user_text (str): The user input text.
        
    Returns:
        str: The formatted prompt string.
    """
    return (
        "<|startoftext|><|im_start|>system\n"
        + system_prompt
        + "<|im_end|>\n<|im_start|>user\n"
        + "Source Document:\n---\n"        
        + user_text+"\n"
        + "---\n"
        + "<|im_end|>\n<|im_start|>assistant\n"
    )


def ollama_generate_stream(
    ollama_url: str,
    model: str,
    prompt: str,
    timeout_s: int = 900,
    print_stream: bool = True,
) -> str:
    """
    Chama o Ollama com stream=True.
    - Vai imprimindo os chunks em tempo real (se print_stream=True)
    - Retorna a resposta completa concatenada
    """
    resp = requests.post(
        ollama_url,
        json={"model": model, "prompt": prompt, "stream": True},
        stream=True,
        timeout=timeout_s,
    )
    resp.raise_for_status()

    full = []
    for line in resp.iter_lines(decode_unicode=True):
        if not line:
            continue
        # cada linha é um JSON
        obj = json.loads(line)
        chunk = obj.get("response", "")
        if chunk:
            full.append(chunk)
            if print_stream:
                print(chunk, end="", flush=True)

        if obj.get("done", False):
            break

    if print_stream:
        print()  # newline no final

    return "".join(full)


def ollama_generate(
    ollama_url: str,
    model: str,
    prompt: str,
    timeout_s: int = 900,
) -> str:
    """
    Modo não-stream (stream=False) – devolve resposta de uma vez.
    """
    resp = requests.post(
        ollama_url,
        json={"model": model, "prompt": prompt, "stream": False},
        timeout=timeout_s,
    )
    resp.raise_for_status()
    return resp.json()["response"]


def ollama_generate_plain(ollama_url: str, model: str, system: str, prompt: str, timeout_s: int = 900) -> str:
    
    print("\nPLAIN PROMPT:\n", prompt)
    resp = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "LFM2-1.2B-Extract-Q4_K_M.gguf:latest",
        "prompt": prompt,
        "raw": True, 
        "stream": False,
    },
    )
    resp.raise_for_status()
    return resp.json()["response"]