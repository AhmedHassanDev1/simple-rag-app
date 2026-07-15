def Prompt(user_message: str, contexts: list[str]) -> str:
    context = "\n\n".join(contexts)
    prompt = f"""
    Use only the following context.

    Context:
    {context}

    Question:
    {user_message}
    """
    return prompt
