from google import genai
import re

api_key = "YOUR API KEY HERE"

client = genai.Client(api_key=api_key)

duvida = input("Digite sua dúvida: ")
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=duvida
)

# Gera nome de arquivo seguro a partir da dúvida
fname = duvida.strip().replace(' ', '_')
# Remover caracteres não permitidos em nomes de arquivo
fname = re.sub(r'[\\/*?:"<>|]', '', fname)
if not fname:
    fname = "resposta"
filename = f"{fname}.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write(response.text)

print(f"Resposta salva em: {filename}")