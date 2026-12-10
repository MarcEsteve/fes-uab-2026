# UAB Network Monitor — SQLite + Python Masterclass

Material de live coding de 15 minuts per a la masterclass de **Fonaments d'Enginyeria de Software (FES)** de la UAB. El projecte utilitza exclusivament Python 3, `sqlite3`, `pathlib`, `html` i `IPython.display`, sense serveis externs ni dependències addicionals.

## Contingut

- `01_SQLite_Python_Masterclass.ipynb`: notebook principal, amb cel·les del **recorregut principal** i ampliacions identificades.
- `campus_demo.db`: es genera automàticament en executar el notebook; **no forma part del lliurament**.

Les dades de la demostració són completament fictícies.

## Preparar la demostració

1. Obre la carpeta del repositori amb Visual Studio Code.
2. Obre `masterclass-sqlite/01_SQLite_Python_Masterclass.ipynb`.
3. Selecciona un kernel de **Python 3**.
4. Comprova que a la carpeta `masterclass-sqlite` **no existeix** `campus_demo.db`.
5. Executa el recorregut principal en ordre, de la secció 00 a la 13.
6. No executis la cel·la opcional de tancament fins que acabin tots els blocs de la masterclass.

La carpeta de treball importa: `sqlite3.connect("campus_demo.db")` escriu al directori actiu del kernel. Si VS Code executa el notebook amb l'arrel del repositori com a directori actiu, el fitxer pot aparèixer allà. Per obtenir el comportament més clar, obre el notebook des de `masterclass-sqlite` o comprova la ruta absoluta mostrada a la secció 02.

## Preparar una base de dades nova

Abans de cada demostració, elimina **manualment i de manera explícita només el fitxer de prova** `campus_demo.db`. Per exemple, des de l'arrel del repositori amb PowerShell:

```powershell
Remove-Item .\masterclass-sqlite\campus_demo.db
```

Si el fitxer es va crear a l'arrel perquè aquesta era la carpeta de treball del kernel, l'ordre equivalent és:

```powershell
Remove-Item .\campus_demo.db
```

Verifica primer amb `Test-Path` que el fitxer afectat és exactament el de la demostració:

```powershell
Test-Path .\masterclass-sqlite\campus_demo.db
```

No utilitzis una ordre massiva ni eliminis cap altra base de dades.

### Per què és important reiniciar

La columna `nom` té la restricció `UNIQUE`. Si executes de nou les cel·les `INSERT` sobre una base de dades que ja conté els cinc dispositius, SQLite pot generar `sqlite3.IntegrityError`. El notebook **no amaga aquest error**, perquè és una prova útil que l'esquema protegeix la integritat de les dades.

## Validació ràpida esperada

Després de les seccions d'inserció, una base de dades nova ha de contenir:

- 5 dispositius;
- 4 dispositius actius i 1 inactiu;
- latència mitjana de 32,25 ms, ignorant `NULL`;
- `NULL` com a latència del `Sensor IoT D`.

El dashboard opcional obté tots els indicadors i totes les files directament de SQLite i es pot tornar a executar després de modificar dades.

## Guia d'ús docent

- **Recorregut principal (15 minuts):** seccions 00–10, 12 i 13.
- **Ampliació opcional:** `PRAGMA` i dashboard visual.
- **Tancament opcional:** `conn.close()` només al final de tota la classe.
- Mantén oberta la connexió després del recorregut principal per als blocs posteriors sobre CRUD i consultes SQL.

## Referències oficials

- [Documentació de `sqlite3` a Python](https://docs.python.org/3/library/sqlite3.html)
- [Classes d'emmagatzematge i tipus de dades de SQLite](https://www.sqlite.org/datatype3.html)
- [Sintaxi `CREATE TABLE` de SQLite](https://www.sqlite.org/lang_createtable.html)
