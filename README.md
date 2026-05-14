# Anthropic API Proxy 🚀

Lokalny serwer Flask, który proxy'uje żądania do API Anthropic Claude. Pozwala na komunikację z Claude API z poziomu przeglądarki (np. claude.ai) bez CORS-owych problemów.

## Wymagania

- Python 3.8+
- Klucz API Anthropic (z https://console.anthropic.com/)

## Instalacja

### 1. Klonuj repozytorium

```bash
git clone https://github.com/mcjkiszewski7-cmyk/ania.git
cd ania
```

### 2. Stwórz wirtualne środowisko (opcjonalnie, ale zalecane)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Zainstaluj zależności

```bash
pip install -r requirements.txt
```

### 4. Ustaw zmienną środowiskową

**Skopiuj plik `.env.example` na `.env`:**

```bash
cp .env.example .env
```

**Edytuj `.env` i wstaw swój klucz API:**

```
ANTHROPIC_API_KEY=sk-ant-...
```

**LUB ustaw zmienną bezpośrednio:**

```bash
# Windows
set ANTHROPIC_API_KEY=sk-ant-...

# Mac/Linux
export ANTHROPIC_API_KEY=sk-ant-...
```

### 5. Uruchom proxy

```bash
python proxy.py
```

Proxy powinna być dostępna na: **http://localhost:5050**

## Użycie

### Endpoint `/health`

Sprawdź, czy serwer działa i czy klucz API jest ustawiony:

```bash
curl http://localhost:5050/health
```

Odpowiedź:
```json
{"status": "ok", "api_key_set": true}
```

### Endpoint `/v1/messages`

Proxy'uj żądania do Anthropic API:

```bash
curl -X POST http://localhost:5050/v1/messages \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-3-5-sonnet-20241022",
    "max_tokens": 1024,
    "messages": [
      {"role": "user", "content": "Cześć Claude!"}
    ]
  }'
```

## Bezpieczeństwo

⚠️ **WAŻNE:**

1. **Nie commituj `.env` do repozytorium** — plik `.gitignore` chroni ten plik
2. **Nigdy nie udostępniaj klucza API publicznie**
3. **Używaj zmiennych środowiskowych** do przechowywania sekretów
4. **Proxy działa na `0.0.0.0:5050`** — chroni dostęp w sieci lokalnej

## Struktura projektu

```
ania/
├── proxy.py              # Główny serwer Flask
├── requirements.txt      # Zależności Python
├── .env.example          # Szablon zmiennych środowiskowych
├── .gitignore            # Plik do ignorowania sekretów
└── README.md             # Ta dokumentacja
```

## Troubleshooting

### `ModuleNotFoundError: No module named 'flask'`

Upewnij się, że zainstalowałeś zależności:
```bash
pip install -r requirements.txt
```

### `Brak ANTHROPIC_API_KEY w zmiennych środowiskowych`

Ustaw zmienną środowiskową:
```bash
# Windows
set ANTHROPIC_API_KEY=sk-ant-...

# Mac/Linux
export ANTHROPIC_API_KEY=sk-ant-...
```

### Proxy nie odpowiada

Sprawdź, czy:
1. Port 5050 nie jest zajęty
2. Serwer Flask się uruchomił prawidłowo
3. Połączenie internetowe działa

## Licencja

MIT

## Autor

Maciej 🚀