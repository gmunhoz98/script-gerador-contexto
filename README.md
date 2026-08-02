# Codebase Context Generator 🚀

Uma ferramenta CLI em Python elegante e rápida projetada para transformar bases de código inteiras em um único arquivo de texto estruturado. Ideal para alimentar LLMs (como ChatGPT, Claude e Gemini) com o contexto completo do seu projeto.

## ✨ Funcionalidades

- **Mapeamento Inteligente**: Lê o diretório do seu projeto e extrai o conteúdo de todos os arquivos.
- **Respeito ao Gitignore**: Utiliza `pathspec` para imitar perfeitamente o comportamento do `.gitignore`, pulando pastas como `node_modules`, `__pycache__`, `.git`, etc.
- **Saída Organizada**: Cria automaticamente uma pasta isolada chamada `context_output/` para não poluir a raiz do seu repositório.
- **Interface Profissional**: Apresenta uma barra de progresso visual rica (via `rich`) e estatísticas de processamento no terminal.
- **Nomeação Dinâmica**: O arquivo `.txt` gerado adota automaticamente o nome da pasta do projeto.

## 📦 Instalação

1. Clone o repositório ou baixe os arquivos.
2. É recomendado usar um ambiente virtual (opcional, mas recomendado).
3. Instale as dependências executando:

```bash
pip install -r requirements.txt
```

## 🛠️ Como usar

Via terminal, chame o script passando o caminho da pasta do projeto que você deseja analisar. 

```bash
python main.py /caminho/para/seu/projeto
```

Se você executar apenas `python main.py` sem passar argumentos, ele analisará o diretório atual em que você se encontra.


Feito por: Gabriel Munhoz