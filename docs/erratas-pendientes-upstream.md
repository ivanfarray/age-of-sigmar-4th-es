# Erratas oficiales pendientes de BSData

## Correcciones de datos pendientes de BSData

No son erratas de Games Workshop, sino fallos de los datos de BSData que el
fork corrige mientras BSData no los publica. Cada una tiene su prueba en
`tools/test-official-errata.py`.

- **Knight-Zephyros es Legends** (4 de noviembre de 2026). Pasó a Warhammer
  Legends el 1 de junio de 2025, pero su entrada de `Stormcast Eternals -
  Library.cat` no lleva la categoría `Legends` que tienen los demás héroes
  retirados. BSData cerró el aviso
  [#1075](https://github.com/BSData/age-of-sigmar-4th/issues/1075) sin
  añadirla. Al integrar BSData, comprueba si ya la incluye; si es así, quita
  la corrección local y adopta su ID.

## Battletome: Seraphon transcrito a mano (11 de diciembre de 2026)

El repositorio de BSData ya no existe (`BSData/age-of-sigmar-4th` responde
404), así que el battletome de Serafones y sus perfiles de noviembre de 2026
se han escrito directamente en el fork. Afecta a `Seraphon.cat`,
`Seraphon - Library.cat`, `Lores.cat` y al nuevo
`Seraphon - Envoys of Tepok.cat`. Los nombres ingleses de las novedades
(Tetaxi, formaciones, rasgos, artefactos, plegarias y Ejército de Renombre)
son traducciones propias del texto español, porque no hay fuente inglesa.
Si vuelve a haber una fuente inglesa oficial, sustituye estos nombres por los
suyos y conserva los IDs.

## Rules Updates de diciembre de 2026 (16 de diciembre de 2026)

Documento acumulado de GW. Se aplica solo lo marcado como NEW o UPDATED
(Darkflame Pendant, Brodd's Bellows, Glamourweave e Immortal Ego ya entraron
con las reglas de Azote de Aqshy):

- **Ossiarch Bonereapers**: Utterly Unquestioning y Elongated Tibias.
- **Daughters of Khaine**: Paragon of Slaughter pasa a tu fase de combate.
- **Disciples of Tzeentch**: Masters of the Silver Towers (las dos Gaunt
  Summoner).
- **Flesh-eater Courts**: Countless Servants sin tirada; Infected se puede usar
  aunque la unidad haya sido destruida.
- **Gloomspite Gitz**: Let's Get Bouncin'! suma 1 a herir.
- **Idoneth Deepkin**: Twin Tides (UPDATED).
- **Maggotkin of Nurgle**: Vectors of Contagion, Denizens of the Garden y
  Filth-laden Daemonic Blooms pasan a ser habilidades activadas.
- **Ogor Mawtribes**: Grub's Up, Mateys! cuenta 'Eat 'Em Alive' este turno
  (UPDATED).
- **Soulblight Gravelords**: Horror Unending (activada), Tide of Bones and
  Blades y Gut-wrenching Howl.
- **Sons of Behemat**: los cuatro rasgos de batalla suman la ronda de batalla
  a la tirada; Quit Hogging Da Fun! en cualquier fase de combate; cualquier
  número de unidades puede tener una Realm-shaking Rampage (se quita el máximo
  de 1 por ejército del grupo).

No se tocan: las erratas marcadas DELETED (Twilit Sorceries, Shards of
Valagharr y el Faction Pack de Seraphon, ya sustituidos por las versiones
actuales), las FAQ, la regla 4.1 del General's Handbook 2026-27 (Regiments of
Renown) y el Slann de Path to Glory, que no están en los catálogos.

## Reglas de Azote de Aqshy de diciembre de 2026 (16 de diciembre de 2026)

Nuevas versiones de las reglas de facción de Azote de Aqshy de Sons of
Behemat, Slaves to Darkness, Sylvaneth y Soulblight Gravelords. Comparadas
entero con el fork, solo cambian cinco reglas; el resto coincide:

- **Rock Bottom** (Brodd's Bellows, `Lores.cat`): **Ward (6+)** → **Ward (5+)**.
- **Vocal Tectonics** (Brodd's Bellows): valor de cántico 5 → 4.
- **Darkflame Pendant** (Infernal Treasures de Slaves to Darkness): de daño
  máximo 1 a restar 1 a la característica de Damage.
- **Glamourweave** (Relics of Nature de Sylvaneth) e **Immortal Ego** (The
  Cursed Bloodlines de Soulblight Gravelords): la repetición es por turno, no
  por fase. Las versiones de otras tablas (Treasures of the Warglade, Undying
  Tyrants) no cambian.

## Battle Profiles de diciembre de 2026 (16 de diciembre de 2026)

Aplicados a mano desde el PDF oficial, porque BSData ya no publica. Se han
tomado las 274 filas marcadas con ✹ (unidades, mejoras, formaciones, saberes,
terreno de facción y Regimientos de Renombre) y se ha puesto su nuevo coste en
todos los catálogos donde aparece cada entrada, en inglés y en español, con la
revisión de cada catálogo incrementada. Las mejoras que pasan de 0 puntos a
tener coste reciben su bloque `<costs>`.

- **Diferencias previas.** Melusai Ironscale (100), Lord-Celestant on
  Stardrake (490) y Ma Maegran (370) no estaban en el valor anterior que
  indica el PDF; quedan en el nuevo (170, 450 y 350).
- **Héroes de Serafones.** El PDF de diciembre da a once héroes de Serafones
  puntos distintos de los transcritos el 11 de diciembre desde el PDF español
  (por ejemplo, Lord Kroak 410 → 330 y Slann Starmaster 260 → 230), sin
  marcarlos con ✹. Se adoptan los del PDF de diciembre, que es el más reciente.
- **Sin aplicar.** El nuevo Grombrindal, the White Dwarf (Issue 530), del
  Ejército de Renombre Wayfarers, no existe todavía en el fork.

`tools/test-official-errata.py` comprueba una muestra de estos costes.

## Reconciliación con BSData del 11 de noviembre de 2026

El merge hasta `487e2d9` incorpora los seis costes pendientes de Pyrofane Cult,
The Roving Maw e Ironsunz. Se archivan esas entradas y sus tres revisiones de
catálogo en `resolved`, con el commit que las absorbió. Quedan **30 entradas
locales** de septiembre. Los originales de esos tres catálogos coinciden ya
con BSData. Las dos decisiones adicionales indicadas arriba se conservan.

Los apartados siguientes describen el estado histórico de cada actualización.

## Reconciliación con BSData del 4 de noviembre de 2026

BSData publicó su versión de estas erratas el 28 de septiembre (`4ac427f`,
«September 2026 battle profiles and rules updates (#1368)») y el fork la ha
integrado con un merge hasta `d2334be`. De las 688 entradas del manifiesto,
649 quedan resueltas: 433 porque BSData publica el mismo contenido y 216
porque se adopta su implementación, que a veces usa otros IDs (por ejemplo,
las categorías Thaumaturgical Specialist y Mortisan Vizier). Están archivadas
en la lista `resolved` del manifiesto, con el commit que las absorbió.

Siguen siendo locales 39 entradas, rebasadas sobre la versión de BSData:

- **Puntos de Ejércitos de Renombre.** BSData considera que Pyrofane Cult y
  The Roving Maw tienen precios propios y no los actualiza. Battle Profiles no
  publica precios aparte para ellos, así que se mantiene el de la facción:
  Gaunt Summoner on Disc of Tzeentch 190, Ogroid Thaumaturge 120,
  Slaughtermaster 160, Butcher 170 y Gluttons 210. También Ogor Gluttons en
  Ironsunz: 210.
- **Campeones con refuerzo.** Se mantienen los límites del fork en las unidades
  que pasan a poder reforzarse: 10 de Slaves to Darkness, Khainite
  Shadowstalkers, Kruleboyz Monsta-killaz, Teratic Cohort, Hunters of Huanchi y
  Askurgan Trueblades. Pyregheists sigue con un único campeón aunque se
  refuerce; BSData lo duplica.
- **Regimientos.** Gunnar Brand admite Oathsworn y Bloodwrack Shrine admite
  Coven Matriarch. El Saurus Scar-Veteran on Aggradon (Scourge of Aqshy) sigue
  pudiendo unirse como Favoured Spawning: BSData retira esa nota, pero la
  página 18 del Battle Profiles de septiembre la conserva.
- Las revisiones de los catálogos que llevan alguno de estos cambios.

Las pruebas de `tools/test-official-errata.py` comprueban ahora la
implementación de BSData para Skink Starpriest, Skink Starseer y Favoured
Spawning, y el caso del Aggradon de Aqshy.

## Actualización del 23 de septiembre de 2026

Aplicada al fork el 25 de septiembre, sobre BSData
`d1f97bc9a3c4d65a13add36ed48082866c4e7942`. La integración previa de BSData
es un merge real (`18feb42`); las correcciones anticipadas de Games Workshop
se mantienen como cambios locales identificables.

Las fuentes son las [descargas oficiales de Age of Sigmar](https://www.warhammer-community.com/en-gb/downloads/warhammer-age-of-sigmar/),
actualizadas el 23 de septiembre:

- [Battle Profiles](https://assets.warhammer-community.com/eng_23-09_aos_core&key_battle_profiles-0amt68pt5c-vjtgulelgr.pdf): puntos, mejoras con coste, opciones de regimiento y unidades que ahora se pueden reforzar.
- [Rules Updates](https://assets.warhammer-community.com/eng_23-09_aos_core&key_rule_updates-eu6fu82jl3-dlyuiignte.pdf): comprobación de las correcciones de reglas representadas en los catálogos.
- Los documentos de Scourge of Aqshy de Slaves to Darkness, Fyreslayers,
  Sons of Behemat, Idoneth Deepkin, Soulblight Gravelords y Ogor Mawtribes,
  y el suplemento de Cities of Sigmar. Sus archivos exactos están registrados
  en el manifiesto enlazado abajo.

Se han actualizado los costes y las restricciones que faltaban, incluidas sus
copias en otros catálogos cuando representan la misma unidad. Los tamaños
reducidos conservan su coste propio. Los nuevos refuerzos duplican los modelos
y los puntos; los campeones siguen los límites de su warscroll.

También se han corregido Oracular Visions del Chaos Sorcerer Lord a pie y el
warscroll de Gatebreaker Mega-Gargant de Aqshy, incluida su selección de armas.
Las variantes de Aqshy de Gatebreaker y Mancrusher usan BIG y LITTLE,
respectivamente. No se vuelve a aplicar lo que ya estaba incorporado en BSData,
como las correcciones recientes de Nighthaunt, Tzeentch, Skaven y Ogors.

Ejemplos de los valores actuales de Ogors: Redd 420 puntos, Morga 420,
Gluttons 210, Hunters with Sabrefangs 170 y Maw-Cult Fanatics 10. Conviene volver
a validar las listas guardadas después de actualizar los datos.

Las FAQ generales y los planes de batalla que no tienen representación en los
catálogos se consultan en el PDF. La corrección de Rotmire Creed en **Spearhead:
Bubonic Cell** pertenece a ese modo de juego, que este repositorio no modela;
no se ha trasladado a la unidad de batalla campal. Stumblefoot Gargant ya
estaba ausente del catálogo de BSData.

## Registro de las diferencias

[El manifiesto del 23 de septiembre](erratas/2026-09-23.json) conserva la revisión
base, las fuentes, los archivos, los identificadores y las huellas del contenido
anterior y corregido. No contiene copias de los PDF. Las revisiones de los
catálogos modificados se incrementan para distribuir la actualización.

Los originales ingleses contienen la corrección de reglas; los diccionarios de
`translations/` contienen el español. Los archivos `_es.cat` y `_es.gst` se
generan con las herramientas habituales. Esta es una excepción documentada a
la regla habitual de no modificar originales: el fork difiere temporalmente
de BSData para adelantar una corrección oficial.

Desde la raíz del repositorio, en PowerShell:

```powershell
python tools/verify-official-errata.py
git fetch upstream
python tools/verify-official-errata.py --upstream upstream/main --details
```

El primer comando comprueba que los cambios locales siguen como se registraron.
El segundo comparador clasifica cada entrada:

| Resultado | Qué significa | Qué revisar |
| --- | --- | --- |
| `coincide` | BSData tiene el mismo ID y contenido corregido. | Confirmar la regla y conservar su implementación. |
| `pendiente` | BSData mantiene el contenido anterior, o aún no tiene el ID nuevo. | Mantener la corrección local y buscar también por nombre: BSData puede usar otro ID. |
| `revisar` | El contenido de BSData es distinto de ambas versiones. | Comparar las reglas y la estructura manualmente. |

La comparación ignora diferencias de formato XML, pero no reorganizaciones de
los elementos. Una coincidencia de huellas no valida por sí sola la legalidad
de una lista. Las revisiones del catálogo son metadatos y pueden requerir una
decisión independiente del contenido de las reglas.

## Cuando BSData publique su versión

1. Trabaja con el árbol limpio. Ejecuta la comparación anterior **antes del
   merge** y guarda su resultado para revisar las entradas afectadas.
2. Sigue [la guía de actualización](../ACTUALIZAR-DESDE-BSDATA.md) e integra
   `upstream/main` con un merge real. No reviertas todo el commit de erratas:
   podrías perder correcciones que BSData aún no haya publicado.
3. Revisa todas las entradas pendientes, aunque Git no señale conflictos.
   Un cambio equivalente con otro ID puede producir dos opciones duplicadas
   sin conflicto textual. Comprueba unidades, armas, mejoras, categorías,
   límites y referencias al sustituirlas.
4. Cuando ambas implementaciones representen la misma regla, adopta los IDs y
   la estructura de BSData y elimina la implementación temporal duplicada.
   Si BSData solo incorpora una parte, conserva el resto del parche local.
5. Actualiza el registro explícitamente después de revisar el cambio: ajusta
   IDs y huellas a la implementación aceptada, o archiva las entradas ya
   resueltas indicando el commit de BSData que las absorbió. No regeneres las
   huellas a ciegas para silenciar una diferencia. Adapta las pruebas si BSData
   cambia los IDs, conservando la comprobación del comportamiento.
6. Extrae y traduce las cadenas nuevas, archiva las sustituidas y regenera los
   archivos españoles según la guía. No edites los `_es` a mano.
7. Ejecuta las comprobaciones y revisa el diff antes de hacer commit y push:

```powershell
python tools/verify-official-errata.py
python tools/test-official-errata.py
python tools/verify-translation.py
python tools/verify-name-coverage.py
python tools/test-name-translation.py
git diff --check
```

El objetivo al cerrar cada errata es que los originales vuelvan a seguir la
implementación de BSData, manteniendo las traducciones y herramientas del fork.
El verificador es de solo lectura: no resuelve conflictos ni elimina parches.
