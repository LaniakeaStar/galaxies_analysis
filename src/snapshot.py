"""Carga y preparación de snapshots de la simulación PMR6_Host.

Reúne en una función los pasos del notebook de ejemplo Aplot.ipynb,
en el orden correcto (¡el orden importa!).
"""
import numpy as np
import pynbody

DATA_DIR = '/home/jovyan/PMR6_Host'   # ajustar si la ruta en el Binder es otra


def fix_tform(sim):
    """Corrección de Jason a las edades (tform) de las estrellas.

    Debe aplicarse JUSTO después de cargar, antes de physical_units(),
    porque opera sobre tform en unidades de la simulación.
    """
    tf = sim.s['tform']
    bad = tf > 0.4e6
    tf[bad] = (tf[bad] - 1e6) * 4.5 + 597.53125


def load_snapshot(name, orient=True, data_dir=DATA_DIR):
    """Carga un snapshot, corrige tform, pasa a kpc y (opcional) lo orienta face-on.

    name : p. ej. 'AMNH.010000'
    """
    sim = pynbody.load(f'{data_dir}/{name}')
    fix_tform(sim)
    sim.physical_units(distance='kpc')
    if orient:
        # Centra y rota TODA la simulación usando el momento angular de las estrellas
        # (por defecto, dentro de 5 kpc), dejando el disco en el plano x-y.
        pynbody.analysis.angmom.faceon(sim.s)
        # Rotación de 180° en torno al eje y: invierte el sentido de giro,
        # para que el disco rote como la Vía Láctea en la convención galactocéntrica.
        for k in ('x', 'z', 'vx', 'vz'):
            sim[k] *= -1.
    return sim


# Rangos de iord del notebook de ejemplo. Jason avisó que cambian entre modelos.
IORD = dict(
    gas_disc_max=887273,
    gas_halo_max=987273,
    star_start=2987273,
    n_thin=900000,
    star_halo_start=3987273,
    n_star_halo=240000,
)


def component_masks(sim, c=IORD):
    """Máscaras booleanas por componente (según iord)."""
    gi, si = sim.g['iord'], sim.s['iord']
    return dict(
        gas_disc=gi < c['gas_disc_max'],
        gas_halo=(gi > c['gas_disc_max']) & (gi < c['gas_halo_max']),
        star_thin=(si > c['star_start']) & (si < c['star_start'] + c['n_thin']),
        star_thick=(si > c['star_start'] + c['n_thin']) & (si < c['star_halo_start']),
        star_halo=(si > c['star_halo_start']) & (si < c['star_halo_start'] + c['n_star_halo']),
        star_new=si > c['star_halo_start'] + c['n_star_halo'],
    )


def summary(sim):
    """Chequeo rápido: tiempo, número de partículas, rango de iord y tamaño de cada máscara."""
    print('t =', sim.properties['time'].in_units('Gyr'), 'Gyr')
    for fam, sub in (('gas', sim.g), ('dm', sim.d), ('stars', sim.s)):
        print(f'{fam:6s} N={len(sub):>10d}  iord=[{sub["iord"].min()}, {sub["iord"].max()}]')
    for k, m in component_masks(sim).items():
        print(f'  {k:11s} {np.count_nonzero(m):>10d}')
