import typer
from rich.console import Console 
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from pathlib import Path
from shark_guard import SharkGuard # 


app = typer.Typer(help="Jelly Syndicate: SharkGuard CLI")
console = Console()

shark = SharkGuard() #Initialize the Predator

def jelly_header():
    """Splashes the Jelly Syndicate brand at the top of every command."""
    console.print(Panel.fit(
        "[bold #bd93f9] JELLY SYNDICATE[/bold #bd93f9]",
        border_style="#8be9fd"
    ))

@app.command()
def anchor():
    """TIDE 1: Generate a fresh local tooth for this hardware."""
    jelly_header()
    with console.status("[bold #50fa7b]Anchoring to local tides..."):
        result = shark.tide_anchor()
    console.print(f"[bold #50fa7b]{result}:[/bold #50fa7b] The shark has claimed this workstation")

@app.command()
def drift():
    """TIDE 2: Generate a Remora Seed for disaster recovery."""
    jelly_header()
    seed = shark.tide_drift()
    console.print(Panel(
        f"[bold #ffffff]REMORA SEED SECURED:[/bold #ffffff]\n\n[bold #bd93f9]{seed}[/bold #bd93f9]",
        title="[bold #bd93f9]SOVEREIGN BACKUP[/bold #bd93f9]",
        border_style="#bd93f9"
    ))

@app.command()
def sonar(seed: str = typer.Argument(None, help="The Remora Seed String")):
    """TIDE 3: Regrow the tooth using a Remora Seed."""
    jelly_header()
    if not seed:
        seed = Prompt.ask("[bold #8be9fd]Enter Remora Seed[/bold #8be9fd]")
    result = shark.tide_sonar(seed)
    console.print(f"[bold #50fa7b]SONAR COMPLETE:[/bold #50fa7b]{result}")

@app.command()
def clamp(target: str = typer.Argument(..., help="The intel string OR path to a file/folder")):
    """The Attack: Conver intel or files into Sovereign Noise."""
    jelly_header()
    path = Path(target).resolve()
    try:
        #1. Folder Logic (The Directory Walk)
        if path.is_dir():
            with console.status(f"[bold #bd93f9]Biting through directory: {path.name}..."):
                for file_path in path.rglob("*"):
                    if file_path.is_file() and not file_path.suffix == ".shark":
                        _secure_file(file_path)
                    console.print(f"[bold #50fa7b]SYNDICATE SUCCESS:[/bold #50fa7b] Folder {path.name} is now Sovereign Noise.")
        
        #2 File Logic
        elif path.is_file():
            _secure_file(path)
            console.print(f"[bold #50fa7b]FILE CLAMPED:[/bold #50fa7b] {path.name}.shark created.")

        #3 Raw Text Logic (Fallback)
        else:
            blob = shark.clamp(target)
            console.print(f"[bold #bd93f9]DATA CLAMPED (Noise):[/bold #bd93f9]")
            console.print(f"[#ffffff]{blob.decode()}[/#ffffff]")
        
    except Exception as e:
        console.print(f"[bold #ff5555]SYNDICATE ALERT:[/bold #ff5555] {e}")

def _secure_file(file_path:Path):
    with open(file_path, "rb") as f:
        data = f.read()
    blob = shark.clamp(data.decode(errors='ignore'))
    with open(file_path.with_suffix(file_path.suffix + ".shark"), "wb") as f:
        f.write(blob)

@app.command()
def release(target: str = typer.Argument(..., help="The .shark file or noise string")):
    """The Digest: Verify handshake and restore intelligence."""
    jelly_header()
    path = Path(target)
    try:
        if path.is_file() and path.suffix == ".shark":
            with open(path, "rb") as f:
                noise = f.read()
            
            # The Handshake: This will fail if .sting.key is missing
            restored = shark.release(noise)
            
            # Restore the file
            original_path = path.with_suffix('')
            with open(original_path, "w") as f:
                f.write(restored)
            
            console.print(f"[bold #50fa7b]DIGEST COMPLETE:[/bold #50fa7b] Nutrient restored to {original_path.name}")
            console.print(Panel(f"[#ffffff]{restored}[/#ffffff]", title="[bold #8be9fd]RESTORED NUTRIENT[/bold #8be9fd]"))
        else:
            # Fallback for raw string release
            result = shark.release(target.encode())
            console.print(f"[bold #50fa7b]RESTORED NUTRIENT:[/bold #50fa7b] {result}")
            
    except Exception as e:
        console.print(f"[bold #ff5555]SYNDICATE ALERT:[/bold #ff5555] Access Denied. {e}")

@app.command()
def status():
    """Check the operational status of the Shark."""
    jelly_header()
    table = Table(title="Tank Diagnostics", border_style="#50fa7b")
    table.add_column("Sensing", justify="right", style="#8be9fd", no_wrap=True)
    table.add_column("Value", justify="left", style="#ffffff")
    table.add_row("Hardware DNA", shark.dna)
    console.print(table)

if __name__ == "__main__":
    app()

