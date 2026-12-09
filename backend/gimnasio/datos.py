"""Lectura, limpieza y codificacion de los datos de socios.

Las mismas funciones se usan al ENTRENAR (sobre el CSV) y al PREDECIR (sobre
una fila que llega a la API): asi el modelo siempre recibe los datos
preparados de la misma forma.
"""

import pandas as pd
from pathlib import Path

OBJETIVO = "baja"
COLUMNAS_OBLIGATORIAS = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
    OBJETIVO,
]
COLUMNAS_CON_NULOS = ["visitas_mes", "cuota_mensual"]
PLANES = {"basico": 0, "estandar": 1, "premium": 2}
SI_NO = {"no": 0, "si": 1}
# Orden exacto de columnas que recibe el modelo
VARIABLES = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
]


def cargar_datos(ruta) -> pd.DataFrame:
    # TODO B1
    ruta = Path(ruta)
    df = pd.read_csv(ruta)

    for columna in COLUMNAS_OBLIGATORIAS:
        if columna not in df.columns:
            raise ValueError(
                f"El dataframe no tiene la columna {columna}, y es obligatoria."
            )

    return df


def normalizar_texto(valor) -> str:
    # TODO B2
    return valor.strip().lower()


def quitar_filas_nulas_baja(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna(subset=[OBJETIVO], axis=0)


def rellenar_nulos(df: pd.DataFrame) -> pd.DataFrame:
    for columna in COLUMNAS_CON_NULOS:
        mediana = df[columna].median()
        df[columna] = df[columna].fillna(mediana)
    return df


def normalizar_columnas(df: pd.DataFrame) -> pd.DataFrame:
    for columna in ["plan", "entrenador_personal"]:
        df[columna] = df[columna].apply(normalizar_texto)
    return df


def limpiar(datos: pd.DataFrame) -> pd.DataFrame:
    # TODO B2
    df = datos  # creamos la copia
    df = quitar_filas_nulas_baja(df)
    df = rellenar_nulos(df)
    df = normalizar_columnas(df)
    return df


def codificar(datos: pd.DataFrame) -> pd.DataFrame:
    codificado = datos.copy()
    codificado["plan"] = codificado["plan"].replace(PLANES).astype(int)
    # TODO B3
    # creo que lo anterior es más sencillo así: df["plan"].map(PLANES)
    codificado["entrenador_personal"] = codificado["entrenador_personal"].map(SI_NO)
    return codificado[VARIABLES]
