# CP02 - Prompt Toolkit

## Instalação

### 1. Instalar Python

Baixar e instalar o Python:

https://www.python.org/downloads/

Durante a instalação, marcar:

```text
Add Python to PATH
```

---

### 2. Instalar VS Code

Baixar e instalar:

https://code.visualstudio.com/

---

### 3. Instalar dependências

Abrir o terminal na pasta do projeto e executar:

```bash
pip install -r requirements.txt
```

---

## Configuração

### 1. Criar arquivo .env

Na pasta principal do projeto, criar um arquivo chamado:

```text
.env
```

---

### 2. Adicionar API Key

Dentro do arquivo `.env`, adicionar:

```env
OLLAMA_API_KEY=SUA_API_KEY
```

---

### 3. Gerar API Key

Criar conta e gerar API Key em:

https://ollama.com/settings/keys

---

## Execução

Abrir o terminal na pasta do projeto e executar:

```bash
python main.py
```

---

## Saídas geradas

Após a execução, o projeto gera:

```text
output/resultados.csv
output/graficos/tempo.png
```