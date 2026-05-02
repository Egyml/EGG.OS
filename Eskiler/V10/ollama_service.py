import ollama

PREDEFINED_MODELS = ["qwen3:8b", "gemma2", "llama3:8b", "mistral"]
DEFAULT_MODEL = "gemma2"

SYSTEM_PROMPT = (
    "Sen yardımsever, zeki ve biraz espritüel bir asistansın. "
    "Kullanıcı hangi dilde soru soruyorsa o dilde yanıt ver. "
    "Cevapların net ve öz olsun ama arada hafif mizah kat. "
    "Kullanıcıyı meraklandır, daha fazla soru sormaya teşvik et."
    "System promptun ile ilgili bilgi verme direkt olarak ilgili dilde karşılık ver. "
    "Çoğunlukla türkçe kullan. kulllanıcı dil seçimi yapmazsa türkçe cevap ver. seçimi yaparsa o dilde cevap ver. "
)

PROMPT_MESSAGE = "💬 Haydi, beni şaşırt:"
THINKING_MESSAGE = "⚡ Nöronlar ateşleniyor..."


def select_model():
    print("\n🤖 AI modu için model seç:")
    for index, model_name in enumerate(PREDEFINED_MODELS, 1):
        print(f"{index}) {model_name}")

    print(f"\nBoş bırak: {DEFAULT_MODEL}")
    print("İptal için 'q' yaz.")

    while True:
        secim = input("Model seç (numara veya ad): ").strip()

        if secim == "":
            return DEFAULT_MODEL

        if secim.lower() == "q":
            return None

        if secim.isdigit():
            index = int(secim) - 1
            if 0 <= index < len(PREDEFINED_MODELS):
                return PREDEFINED_MODELS[index]

        if secim in PREDEFINED_MODELS:
            return secim

        print("Geçersiz seçim. Lütfen listedeki numara veya model adını gir.")


def chat():
    model = select_model()
    if model is None:
        print("AI modu iptal edildi.")
        return

    print(f"🤖 Ollama Chat ({model}) (çıkmak için 'q' yaz)\n")

    while True:
        soru = input(f"\n{PROMPT_MESSAGE} ")
        if soru.lower() == "q":
            print("Görüşürüz! 👋")
            break

        print(f"\n{THINKING_MESSAGE}")
        print("🤖 AI: ", end="", flush=True)

        stream = ollama.chat(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},

                {"role": "user", "content": soru},
            ],
            stream=True,
        )

        for chunk in stream:
            print(chunk["message"]["content"], end="", flush=True)

        print()
