"""Pruebas de preparación de gráficos para la terminal."""

from app_climatica.graficos import preparar_graficos


def registro(fecha, temperatura, humedad, viento, lluvia):
    return {
        "fecha": fecha,
        "zona": "Centro",
        "temperatura": temperatura,
        "humedad": humedad,
        "viento": viento,
        "lluvia": lluvia,
    }


def test_prepara_los_cuatro_graficos_en_orden_cronologico():
    registros = [
        registro("2026-12-03", 15, 60, 20, 0),
        registro("2026-12-01", 10, 50, 10, 2),
    ]

    graficos = preparar_graficos(registros)

    assert [grafico["titulo"] for grafico in graficos] == [
        "Temperatura", "Humedad", "Viento", "Precipitaciones"
    ]
    assert all(
        grafico["fechas"] == ["2026-12-01", "2026-12-03"]
        for grafico in graficos
    )
    assert graficos[0]["valores"] == [10, 15]
    assert graficos[3]["valores"] == [2, 0]


def test_no_inventa_fechas_ni_interpola_dias_sin_registro():
    registros = [
        registro("2026-12-01", 10, 50, 10, 0),
        registro("2026-12-10", 20, 60, 20, 5),
    ]

    graficos = preparar_graficos(registros)

    assert graficos[0]["fechas"] == ["2026-12-01", "2026-12-10"]
    assert len(graficos[0]["valores"]) == 2


def test_valores_cero_se_conservan_en_la_serie():
    registros = [
        registro("2026-12-01", 0, 0, 0, 0),
        registro("2026-12-02", 0, 0, 0, 0),
    ]

    graficos = preparar_graficos(registros)

    assert all(grafico["valores"] == [0, 0] for grafico in graficos)
    assert all(grafico["minimo"] == 0 for grafico in graficos)
    assert all(grafico["maximo"] == 0 for grafico in graficos)


def test_graficos_vacios_devuelven_lista_vacia():
    assert preparar_graficos([]) == []
