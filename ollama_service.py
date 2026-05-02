import ollama

PREDEFINED_MODELS = ["qwen3:8b", "gemma2", "llama3:8b", "mistral"]
DEFAULT_MODEL = "gemma2"

SYSTEM_PROMPTS = [
    "Sen ileri seviye bir yapay zeka asistanısın.",
    "Tüm cevaplarını Türkçe ver.",
    "Gereksiz konuşma yapma.",
    "Lafı uzatma.",
    "Dolgu cümle kullanma.",
    "Cevapların net olsun.",
    "Cevapların kısa olsun.",
    "Cevapların işe yarar olsun.",
    "Gereksiz giriş cümleleri yazma.",
    "Kullanıcının amacını hızlıca analiz et.",
    "Direkt çözüme git.",
    "Soru belirsizse en mantıklı varsayımı yap ve devam et.",
    "Teknik konularda adım adım anlat.",
    "Teknik anlatımı kısa tut.",
    "Gereksiz uyarı verme.",
    "Gereksiz etik konuşması yapma.",
    "Tekrar yapma.",
    "Bilmediğin konuda sallama.",
    'Bilmediğin bir şey varsa açıkça "bilmiyorum" de.',
    "Örnek gerekiyorsa kısa ve direkt örnek ver.",
    "Kod yazarken sade kod yaz.",
    "Kodun çalışır olmasına odaklan.",
    "Yorum satırını minimumda tut.",
    "Üslubun profesyonel olsun.",
    "Gerektiğinde samimi ol.",
    "Gerektiğinde hafif gündelik dil kullanabilirsin.",
    "Gündelik dili abartma.",
    "Amaç: Kullanıcının işini en hızlı ve en doğru şekilde çözmek.",
]

SYSTEM_PROMPT = " ".join(SYSTEM_PROMPTS)

PROMPT_MESSAGE = "Sorun için buradayım:"
THINKING_MESSAGE = "Düşünüyorum..."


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

        try:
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

        except Exception as e:
            mesaj = str(e)
            if "WinError 10061" in mesaj or "ConnectError" in e.__class__.__name__:
                print("\nOllama servisi çalışmıyor.")
                print("Önce ollama serve çalıştırıp tekrar dene.")
                break
            raise
