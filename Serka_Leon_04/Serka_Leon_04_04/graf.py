def procitaj_ime(tekst):
    if tekst.startswith('"'):
        dijelovi = tekst.split('"', 2)
        if len(dijelovi) != 3:
            raise ValueError("Nedostaje zavrsni navodnik u imenu vrha.")
        return dijelovi[1]
    return tekst.split()[0]


# 1. (a)
def read_pajek(filename):
    names = []
    graph = {}
    sekcija = ""
    ima_lukova = False
    ima_bridova = False
    ima_edges = False
    ima_arcs = False

    with open(filename, encoding="utf-8-sig") as f:
        for red in f:
            red = red.strip()
            if not red or red.startswith("%"):
                continue

            if red.startswith("*"):
                dijelovi = red.split()
                sekcija = dijelovi[0].lower()
                if sekcija == "*vertices":
                    n = int(dijelovi[1])
                    names = []
                    graph = {}
                    for i in range(n):
                        names.append(str(i + 1))
                        graph[i] = {}
                elif sekcija == "*edges":
                    ima_edges = True
                elif sekcija == "*arcs":
                    ima_arcs = True
                else:
                    raise ValueError("Nepodrzana sekcija: " + sekcija)
                continue

            if sekcija == "*vertices":
                dijelovi = red.split(maxsplit=1)
                vrh = int(dijelovi[0]) - 1
                names[vrh] = procitaj_ime(dijelovi[1])
            elif sekcija in ("*edges", "*arcs"):
                dijelovi = red.split()
                a = int(dijelovi[0]) - 1
                b = int(dijelovi[1]) - 1
                tezina = 1
                if len(dijelovi) > 2:
                    tezina = float(dijelovi[2])
                    if tezina.is_integer():
                        tezina = int(tezina)
                graph[a][b] = tezina
                if sekcija == "*edges":
                    ima_bridova = True
                    graph[b][a] = tezina
                else:
                    ima_lukova = True

    if ima_lukova and ima_bridova:
        raise ValueError("Graf sadrzi i bridove i lukove.")
    directed = ima_lukova or (ima_arcs and not ima_edges)
    return names, graph, directed


# 1. (b)
def ispisi_vrh(names, graph, vrh):
    susjedi = []
    for susjed, tezina in graph[vrh].items():
        susjedi.append(f"{names[susjed]} ({tezina:g})")
    print(names[vrh] + ": " + ", ".join(susjedi))


def ispisi_graf(names, graph):
    for vrh in graph:
        ispisi_vrh(names, graph, vrh)


# 1. (c)
def write_pajek(filename, names, graph, directed):
    for ime in names:
        if '"' in ime:
            raise ValueError("Ime vrha sadrzi dvostruki navodnik.")

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"*Vertices {len(names)}\n")
        for i, ime in enumerate(names):
            f.write(f'{i + 1} "{ime}"\n')

        if directed:
            f.write("*Arcs\n")
        else:
            f.write("*Edges\n")
        for a in sorted(graph):
            for b in sorted(graph[a]):
                tezina = graph[a][b]
                if directed or a <= b:
                    red = f"{a + 1} {b + 1}"
                    if tezina != 1:
                        red += f" {tezina}"
                    f.write(red + "\n")


# 1. (d)
def pretvori_graf(stari_graf):
    vrhovi = set(stari_graf)
    for susjedi in stari_graf.values():
        vrhovi.update(susjedi)

    names = sorted(vrhovi)
    indeksi = {}
    graph = {}
    for i in range(len(names)):
        indeksi[names[i]] = i
        graph[i] = {}
    for ime, susjedi in stari_graf.items():
        for susjed in susjedi:
            tezina = 1
            if isinstance(susjedi, dict):
                tezina = susjedi[susjed]
            graph[indeksi[ime]][indeksi[susjed]] = tezina
    return names, graph


# 2. (a)
def broj_vrhova(graph):
    return len(graph)


def broj_bridova(graph, directed=False):
    broj = 0
    for a in graph:
        for b in graph[a]:
            if directed or a <= b:
                broj += 1
    return broj


# 2. (c)
def ulazni_izlazni_stupnjevi(graph, weighted=False):
    ulazni = {}
    izlazni = {}
    for vrh in graph:
        ulazni[vrh] = 0
        izlazni[vrh] = 0
    for a in graph:
        for b, tezina in graph[a].items():
            vrijednost = 1
            if weighted:
                vrijednost = tezina
            izlazni[a] += vrijednost
            ulazni[b] += vrijednost
    return ulazni, izlazni


# 2. (b)
def stupnjevi(graph, directed=False):
    rezultat = {}
    if directed:
        ulazni, izlazni = ulazni_izlazni_stupnjevi(graph)
        for vrh in graph:
            rezultat[vrh] = ulazni[vrh] + izlazni[vrh]
    else:
        for vrh in graph:
            rezultat[vrh] = len(graph[vrh])
            if vrh in graph[vrh]:
                rezultat[vrh] += 1  # Petlja doprinosi stupnju dva puta.
    return rezultat


def najveci_stupanj(graph, directed=False):
    stupanj = stupnjevi(graph, directed)
    if not stupanj:
        return []
    najveci = max(stupanj.values())
    vrhovi = []
    for vrh in graph:
        if stupanj[vrh] == najveci:
            vrhovi.append(vrh)
    return vrhovi


