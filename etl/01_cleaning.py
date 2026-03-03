import pandas as pd
import pyarrow

dfUnis = pd.read_csv(
    "../data/raw/MICRODADOS_ED_SUP_IES_2024.CSV",
    engine = "pyarrow",
    sep=";",
    encoding="latin1",
    usecols=[
        "CO_IES",
        "NO_IES",
        "SG_IES",
        "TP_REDE",
        "CO_MUNICIPIO_IES"
    ],
    dtype={
        "CO_IES": "Int32",
        "NO_IES": "string",
        "SG_IES": "string",
        "TP_REDE": "Int8",
        "CO_MUNICIPIO_IES": "Int32",
    }
)

dfCourses = pd.read_csv(
    "../data/raw/MICRODADOS_CADASTRO_CURSOS_2024.CSV",
    engine = "pyarrow",
    sep=";",
    encoding="latin1",
    usecols=[
        "CO_CURSO",
        "NO_CURSO",
        "CO_IES",
        "TP_MODALIDADE_ENSINO",
        "CO_MUNICIPIO",
        "QT_INSCRITO_TOTAL_DIURNO",
        "QT_INSCRITO_TOTAL_NOTURNO",
        "QT_INSCRITO_TOTAL_EAD",
    ],
    dtype={
        "CO_CURSO": "Int32",
        "NO_CURSO": "string",
        "CO_IES": "Int32",
        "TP_MODALIDADE_ENSINO": "Int8",
        "CO_MUNICIPIO": "Int32",
        "QT_INSCRITO_TOTAL_DIURNO": "Int32",
        "QT_INSCRITO_TOTAL_NOTURNO": "Int32",
        "QT_INSCRITO_TOTAL_EAD": "Int32",
    }
)

dfStates = pd.read_csv(
    "../data/external/estados.csv",
    dtype={
        "codigo_uf": "Int8",
        "nome": "string",
        "sigla": "string",
        "latitude": "float64",
        "longitude": "float64",
    }
)

dfCities = pd.read_csv(
    "../data/external/municipios.csv",
    usecols=[
        "codigo_ibge",
        "nome",
        "latitude",
        "longitude",
        "capital",
        "codigo_uf",
    ],
    dtype={
        "codigo_ibge": "Int32",
        "nome": "string",
        "latitude": "float64",
        "longitude": "float64",
        "capital": "boolean",
        "codigo_uf": "Int8",
    }
)

dfUnis.to_parquet("../data/interim/unis.parquet")
dfCourses.to_parquet("../data/interim/courses.parquet")
dfStates.to_parquet("../data/interim/states.parquet")
dfCities.to_parquet("../data/interim/cities.parquet")