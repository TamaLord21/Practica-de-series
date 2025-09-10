import pandas as pd

UMBRAL_RENOVABLE_ALTO = 80 
UMBRAL_RENOVABLE_BAJO = 70 
UMBRAL_RESIDUO_CIUDAD = 1.5 
UMBRAL_CO2_PAIS = 10 

energia_renovable = pd.Series(
    [85, 78, 65, 92, 55],
    index=['América Latina', 'Europa', 'Asia', 'África', 'América del Norte']
)

residuos_pc = pd.Series(
    [1.2, 1.5, 0.8, 2.1, 1.1],
    index=['Bogotá', 'Nueva York', 'Tokio', 'Dubái', 'París']
)

emisiones_co2 = pd.Series(
    [4.5, 16.2, 7.8, 1.9, 12.5],
    index=['Brasil', 'Estados Unidos', 'Alemania', 'Nigeria', 'Canadá']
)

deforestacion = pd.Series(
    [0.5, 1.2, 0.8, 2.5, 0.3],
    index=['Amazonía', 'Congo', 'Borneo', 'Siberia', 'Canadá']
)

def titulo(txt):
    print(f"\n— {txt} —")

def item(txt):
    print(f"  • {txt}")

if __name__ == "__main__":
    
    prom_ren = energia_renovable.mean()
    max_res = residuos_pc.max()
    min_res = residuos_pc.min()
    prom_co2 = emisiones_co2.mean()
    desv_co2 = emisiones_co2.std(ddof=1)
    total_defor = deforestacion.sum()

    titulo("Métricas generales")
    item(f"Energía renovable (promedio): {round(prom_ren, 2)}%")
    item(f"Residuos per cápita (máx / mín): {max_res} / {min_res} kg/día")
    item(f"CO₂ (promedio ± desvío): {round(prom_co2, 2)} ± {round(desv_co2, 2)} t/cápita")
    item(f"Deforestación total (suma simple): {round(total_defor, 2)}%")

    regiones_alto = energia_renovable[energia_renovable > UMBRAL_RENOVABLE_ALTO]
    ciudad_min = residuos_pc.idxmin()
    paises_co2_bajo = emisiones_co2[emisiones_co2 < UMBRAL_CO2_PAIS]
    zonas_defor_altas = deforestacion[deforestacion > 1]

    titulo(f"Regiones con >{UMBRAL_RENOVABLE_ALTO}% de energía renovable")
    for r, v in regiones_alto.items():
        item(f"{r}: {v}%")

    titulo("Ciudad con menos residuos per cápita")
    item(ciudad_min)

    titulo(f"Países con CO₂ < {UMBRAL_CO2_PAIS} t/cápita")
    for p, v in paises_co2_bajo.items():
        item(f"{p}: {v} t/cápita")

    titulo("Zonas con deforestación > 1%")
    for z, v in zonas_defor_altas.items():
        item(f"{z}: {v}%")

    mapeo_ciudad_a_pais = {
        'Bogotá': 'Brasil',
        'Tokio': 'Alemania',
        'París': 'Brasil',
    }
    candidatas = residuos_pc[residuos_pc < UMBRAL_RESIDUO_CIUDAD].index

    ciudades_ok = []
    for c in candidatas:
        pais = mapeo_ciudad_a_pais.get(c)
        if not pais:
            continue
        co2 = emisiones_co2.get(pais)
        if pd.notna(co2) and co2 < UMBRAL_CO2_PAIS:
            ciudades_ok.append(c)

    titulo(f"Ciudades < {UMBRAL_RESIDUO_CIUDAD} kg/día y país con CO₂ bajo")
    if ciudades_ok:
        for c in ciudades_ok:
            item(c)
    else:
        item("Ninguna según los supuestos actuales.")

    regiones_bajas = energia_renovable[energia_renovable < UMBRAL_RENOVABLE_BAJO]
    cruces_region_bosque = {
        'Asia': 'Borneo',
        'América del Norte': 'Canadá',
    }

    defor_por_region_baja = {}
    for r in regiones_bajas.index:
        bosque = cruces_region_bosque.get(r)
        if bosque in deforestacion.index:
            defor_por_region_baja[r] = deforestacion[bosque]

    titulo("Entre las regiones <70% renovable: menor deforestación asociada")
    if defor_por_region_baja:
        region_min = min(defor_por_region_baja, key=defor_por_region_baja.get)
        item(f"{region_min} (deforestación ~ {defor_por_region_baja[region_min]}%)")
    else:
        item("Sin cruces válidos para estimar.")