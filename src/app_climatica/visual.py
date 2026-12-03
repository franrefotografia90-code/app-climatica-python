"""Componentes de presentación de la aplicación climática.

Este módulo solo se ocupa de la salida visual. No contiene lógica de negocio,
validaciones ni operaciones de almacenamiento.
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def mostrar_cabecera() -> None:
    """Muestra la cabecera principal de la aplicación."""
    console.print(
        Panel(
            "[bold bright_cyan]☁ ESTACIÓN CLIMÁTICA URBANA[/bold bright_cyan]\n"
            "[white]Sistema de registro y seguimiento meteorológico[/white]",
            border_style="bright_cyan",
            padding=(1, 3),
        )
    )


def mostrar_menu() -> None:
    """Muestra el menú principal con el estilo común del proyecto."""
    tabla = Table(
        title="[bold bright_cyan]PANEL DE CONTROL[/bold bright_cyan]",
        show_header=False,
        box=None,
        padding=(0, 1),
    )
    tabla.add_column("Acción", style="white")
    tabla.add_row("[bold bright_cyan]1.[/bold bright_cyan] Registrar datos climáticos")
    tabla.add_row("[bold bright_cyan]2.[/bold bright_cyan] Consultar registros por zona")
    tabla.add_row("[bold bright_cyan]3.[/bold bright_cyan] Consultar emergencias activas")
    tabla.add_row("[bold bright_cyan]4.[/bold bright_cyan] Informe estadístico y gráficos por zona")
    tabla.add_row("[bold bright_cyan]5.[/bold bright_cyan] [bold red]Salir[/bold red]")
    console.print(Panel(tabla, border_style="blue"))


def solicitar_opcion() -> str:
    """Solicita una opción de menú con un prompt visual."""
    console.print("[bold bright_cyan]➜ Selecciona una opción:[/bold bright_cyan]", end=" ")
    return input("").strip()


def solicitar_texto(prompt: str) -> str:
    """Solicita texto al usuario usando el prompt común."""
    console.print(f"[bold cyan]{prompt}[/bold cyan]", end=" ")
    return input("").strip()


def solicitar_numero(prompt: str) -> str:
    """Solicita una medición usando el prompt común."""
    console.print(f"[bold cyan]{prompt}[/bold cyan]", end=" ")
    return input("").strip()


def mensaje_exito(mensaje: str) -> None:
    """Muestra una confirmación."""
    console.print(f"[bold green]✓ {mensaje}[/bold green]")


def mensaje_error(mensaje: str) -> None:
    """Muestra un error o validación fallida."""
    console.print(f"[bold red]✗ {mensaje}[/bold red]")


def mensaje_info(mensaje: str) -> None:
    """Muestra información neutral."""
    console.print(f"[bright_cyan]ℹ {mensaje}[/bright_cyan]")


def mostrar_registro(registro: dict) -> None:
    """Presenta un registro validado en formato de tabla."""
    tabla = Table(title="[bold bright_cyan]REGISTRO CLIMÁTICO[/bold bright_cyan]")
    tabla.add_column("Variable", style="cyan")
    tabla.add_column("Valor", style="bold white")
    tabla.add_row("Fecha", str(registro["fecha"]))
    tabla.add_row("Zona", str(registro["zona"]))
    tabla.add_row("Temperatura", f'{registro["temperatura"]} °C')
    tabla.add_row("Humedad", f'{registro["humedad"]} %')
    tabla.add_row("Viento", f'{registro["viento"]} km/h')
    tabla.add_row("Lluvia", f'{registro["lluvia"]} mm')
    console.print(Panel(tabla, border_style="green"))


def mostrar_registros(registros: list[dict]) -> None:
    """Presenta varios registros climáticos en una tabla de Rich."""
    tabla = Table(
        title="[bold bright_cyan]REGISTROS DE ZONA[/bold bright_cyan]",
        header_style="bold bright_cyan",
    )
    tabla.add_column("Fecha", style="white")
    tabla.add_column("Zona", style="cyan")
    tabla.add_column("Temperatura", justify="right")
    tabla.add_column("Humedad", justify="right")
    tabla.add_column("Viento", justify="right")
    tabla.add_column("Lluvia", justify="right")

    for registro in registros:
        tabla.add_row(
            str(registro.get("fecha", "—")),
            str(registro.get("zona", "—")),
            f'{registro.get("temperatura", "—")} °C',
            f'{registro.get("humedad", "—")} %',
            f'{registro.get("viento", "—")} km/h',
            f'{registro.get("lluvia", "—")} mm',
        )

    console.print(Panel(tabla, border_style="bright_cyan"))


def mostrar_alertas(alertas: list[str]) -> None:
    """Muestra las alertas del registro recién guardado."""
    if not alertas:
        mensaje_info("No se detectaron alertas meteorológicas.")
        return

    tabla = Table(
        title="[bold red]ALERTAS METEOROLÓGICAS[/bold red]",
        show_header=False,
        box=None,
    )
    tabla.add_column("Alerta", style="bold red")
    for alerta in alertas:
        tabla.add_row(alerta)
    console.print(Panel(tabla, border_style="red"))


def mostrar_emergencias(emergencias: list[tuple[dict, list[str]]]) -> None:
    """Presenta registros recientes que activan una o varias alertas."""
    tabla = Table(
        title="[bold red]EMERGENCIAS METEOROLÓGICAS ACTIVAS[/bold red]",
        header_style="bold bright_cyan",
    )
    tabla.add_column("Fecha", style="white")
    tabla.add_column("Zona", style="cyan")
    tabla.add_column("Temperatura", justify="right")
    tabla.add_column("Viento", justify="right")
    tabla.add_column("Lluvia", justify="right")
    tabla.add_column("Alertas", style="bold red")

    for registro, alertas in emergencias:
        tabla.add_row(
            str(registro.get("fecha", "—")),
            str(registro.get("zona", "—")),
            f'{registro.get("temperatura", "—")} °C',
            f'{registro.get("viento", "—")} km/h',
            f'{registro.get("lluvia", "—")} mm',
            "\n".join(alertas),
        )

    console.print(Panel(tabla, border_style="red"))


def _formatear_numero(valor: float) -> str:
    """Formatea valores con dos decimales y coma decimal."""
    return f"{valor:.2f}".replace(".", ",")


def mostrar_graficos(graficos: list[dict], zona: str) -> None:
    """Muestra las cuatro series como gráficos compactos en terminal."""
    console.print(
        Panel(
            f"[bold bright_cyan]EVOLUCIÓN DE {zona.upper()}[/bold bright_cyan]\n"
            "[white]Cada carácter representa una observación real en orden cronológico.[/white]",
            border_style="bright_cyan",
        )
    )
    for grafico in graficos:
        tabla = Table(show_header=False, box=None, padding=(0, 1))
        tabla.add_column("Serie", style="cyan")
        tabla.add_column("Evolución", style="bold bright_green", overflow="fold")
        tabla.add_column("Rango", justify="right")
        rango = (
            f'{_formatear_numero(grafico["minimo"])} – '
            f'{_formatear_numero(grafico["maximo"])} {grafico["unidad"]}'
        )
        tabla.add_row(
            f'{grafico["titulo"]} ({grafico["unidad"]})',
            grafico["sparkline"],
            rango,
        )
        fechas = grafico["fechas"]
        detalle = " | ".join(
            f'{fecha}: {_formatear_numero(valor)} {grafico["unidad"]}'
            for fecha, valor in zip(fechas, grafico["valores"])
        )
        pie = (
            f'{len(fechas)} observación(es) · '
            f'{fechas[0]} → {fechas[-1]}'
        )
        console.print(Panel(tabla, title=grafico["titulo"], subtitle=pie))
        console.print(f"[dim]Fecha y valor de cada punto: {detalle}[/dim]")


def mostrar_resumen_estadistico(resumen: dict) -> None:
    """Presenta el informe estadístico de una zona mediante Rich."""
    tabla = Table(
        title="[bold bright_cyan]INFORME ESTADÍSTICO · "
        f'{resumen["zona"]}[/bold bright_cyan]',
        header_style="bold bright_cyan",
    )
    tabla.add_column("Indicador", style="cyan")
    tabla.add_column("Resultado", justify="right", style="bold white")

    filas = (
        ("Número de registros", str(resumen["numero_registros"])),
        ("Temperatura media", f'{_formatear_numero(resumen["temperatura_media"])} °C'),
        ("Temperatura máxima", f'{_formatear_numero(resumen["temperatura_maxima"])} °C'),
        ("Temperatura mínima", f'{_formatear_numero(resumen["temperatura_minima"])} °C'),
        ("Humedad media", f'{_formatear_numero(resumen["humedad_media"])} %'),
        ("Viento medio", f'{_formatear_numero(resumen["viento_medio"])} km/h'),
        ("Viento máximo", f'{_formatear_numero(resumen["viento_maximo"])} km/h'),
        ("Lluvia acumulada", f'{_formatear_numero(resumen["lluvia_acumulada"])} mm'),
        ("Lluvia media por registro", f'{_formatear_numero(resumen["lluvia_media"])} mm'),
        ("Días con lluvia", str(resumen["dias_con_lluvia"])),
        ("Total de alertas", str(resumen["total_alertas"])),
        ("Registros con alertas", str(resumen["registros_con_alertas"])),
    )
    for indicador, resultado in filas:
        tabla.add_row(indicador, resultado)

    periodo = (
        f'{resumen["fecha_inicio"].isoformat()} — '
        f'{resumen["fecha_fin"].isoformat()}'
    )
    console.print(Panel(tabla, border_style="green", subtitle=f"Periodo: {periodo}"))


def separador() -> None:
    """Añade separación visual entre secciones."""
    console.print()
