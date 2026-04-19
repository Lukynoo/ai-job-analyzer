from openai import OpenAI
import trafilatura

# 1. NASTAVENÍ: Klíč a URL
client = OpenAI(api_key="Můj API klíč ")
url_inzeratu = "https://www.prace.cz/firma/y0efqz-k-and-v-elektro-a-s/nabidka/c64b3da7-f6c8-49b1-b5c8-100e6e5687af/?rps=2078"

print("--- STARTUJU AUTOMATIZACI ---")

# 2. STAŽENÍ TEXTU: Python si "sáhne" na web
stazeno = trafilatura.fetch_url(url_inzeratu)
cisty_text = trafilatura.extract(stazeno)

# 3. KONTROLA A MOZEK AI
if cisty_text:
    print("Web úspěšně načten, posílám k analýze...")
    
    # Tady propojuji to, co Python stáhl, s mozkem GPT
    zadani = f"Z tohoto textu inzerátu vytáhni: 1. Název pozice, 2. Plat (pokud je uveden), 3. Top 3 požadavky. Text: {cisty_text}"

    odpoved = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": zadani}]
    )

    # 4. FINÁLNÍ VÝPIS
    print("\n--- VÝSLEDEK ANALÝZY ---")
    print(odpoved.choices[0].message.content)

else:
    print("Chyba: Nepodařilo se z webu vytáhnout žádný text. Zkus jiné URL.")
