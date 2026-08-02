from pathlib import Path
import sys
from typing import List, Set, Tuple
import pathspec
from rich.console import Console
from rich.panel import Panel
from rich.progress import (
    BarColumn,
    Progress,
    SpinnerColumn,
    TaskProgressColumn,
    TextColumn,
    TimeElapsedColumn,
)

console = Console()

# Constantes globais configuradas de forma imutável
EXCLUDED_FILES: Set[str] = {
    ".gitignore",
    ".editorconfig",
    ".browserslistrc",
}

DEFAULT_IGNORES: List[str] = [
    ".git/",
    "node_modules/",
    "__pycache__/",
    ".venv/",
    "*.pdf",
    "*.png",
    "*.jpg",
    "*.zip",
    "*.xml",
    "*.xlsx",
    "*.csv",
]


def load_ignore_spec(project_dir: Path) -> pathspec.PathSpec:
    """Carrega e consolida as regras do .gitignore do projeto alvo com os filtros padrão."""
    ignore_patterns = list(DEFAULT_IGNORES)
    gitignore_path = project_dir / ".gitignore"

    if gitignore_path.is_file():
        try:
            with open(gitignore_path, "r", encoding="utf-8") as f:
                ignore_patterns.extend(f.readlines())
            console.print(
                "[bold green]✔ .gitignore detectado e aplicado a partir do projeto alvo![/bold green]"
            )
        except Exception as e:
            console.print(
                f"[bold yellow]⚠ Erro ao ler .gitignore: {e}. Usando filtros padrão.[/bold yellow]"
            )
    else:
        console.print(
            "[bold yellow]⚠ Nenhum .gitignore encontrado no projeto alvo. Usando apenas filtros padrão.[/bold yellow]"
        )

    return pathspec.PathSpec.from_lines(
        pathspec.patterns.GitWildMatchPattern, ignore_patterns
    )


def collect_valid_files(
    project_dir: Path, spec: pathspec.PathSpec
) -> List[Tuple[Path, str]]:
    """Mapeia recursivamente o diretório, filtrando arquivos ignorados de forma performática."""
    files_to_process: List[Tuple[Path, str]] = []

    for path in project_dir.rglob("*"):
        if path.is_dir():
            continue

        relative_path = path.relative_to(project_dir)

        # Valida se o arquivo está na lista de exclusão estrita ou no padrão do gitignore
        if path.name.lower() in EXCLUDED_FILES or spec.match_file(str(relative_path)):
            continue

        files_to_process.append((path, str(relative_path)))

    return files_to_process


def generate_codebase_context(target_dir_str: str) -> None:
    """Orquestra a extração e consolidação do contexto do código-fonte."""
    project_dir = Path(target_dir_str).resolve()

    if not project_dir.is_dir():
        console.print(
            f"[bold red]Erro: O diretório '{project_dir}' não existe ou não é válido.[/bold red]"
        )
        return

    project_name = project_dir.name or "projeto_contexto"

    # Define o diretório de saída mantendo a referência no diretório onde o script reside
    script_dir = Path(__file__).resolve().parent
    output_dir = script_dir / "context_output"
    output_dir.mkdir(exist_ok=True)

    output_file_path = output_dir / f"{project_name}.txt"

    console.print(
        Panel.fit(
            f"[bold blue]Analisando a base de código:[/bold blue] [green]{project_name}[/green]",
            border_style="blue",
        )
    )

    spec = load_ignore_spec(project_dir)
    files = collect_valid_files(project_dir, spec)
    total_files = len(files)

    if total_files == 0:
        console.print("[bold red]Nenhum arquivo encontrado para análise.[/bold red]")
        return

    processed_count = 0

    try:
        with open(output_file_path, "w", encoding="utf-8") as out_file:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(bar_width=40),
                TaskProgressColumn(),
                TimeElapsedColumn(),
                console=console,
            ) as progress:

                task = progress.add_task(
                    "[cyan]Extraindo contexto...", total=total_files
                )

                for file_path, relative_path in files:
                    try:
                        content = file_path.read_text(encoding="utf-8")

                        out_file.write(f"{relative_path}:\n```\n{content}")
                        if not content.endswith("\n"):
                            out_file.write("\n\n")
                        else:
                            out_file.write("\n\n")
                        out_file.write("```\n\n")

                        processed_count += 1
                    except (UnicodeDecodeError, PermissionError):
                        pass

                    progress.update(task, advance=1)

        console.print(
            f"\n[bold green]✔ Projeto {project_name} foi finalizado![/bold green]"
        )
        console.print(
            f"📄 [bold]Arquivos lidos e analisados:[/bold] {processed_count}/{total_files}"
        )
        console.print(f"📁 [bold]Salvo em:[/bold] {output_file_path}\n")

    except IOError as e:
        console.print(
            f"[bold red]Erro crítico ao gravar arquivo de saída: {e}[/bold red]"
        )


if __name__ == "__main__":
    target_argument = sys.argv[1] if len(sys.argv) > 1 else "."
    generate_codebase_context(target_argument)
