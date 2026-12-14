"""Reproduce the Unit 10 teaching diagrams from the Marburg course ZIP (GDAL, NumPy)."""
from pathlib import Path
from collections import defaultdict
from html import escape
from itertools import groupby

from osgeo import gdal, ogr, osr
import numpy as np

DOCS = Path(__file__).resolve().parents[2] / "docs"
OUT = DOCS / "assets/images/unit10"
RAW = "/vsizip/" + str(DOCS / "assets/data/marburg/marburg_geodaten.zip") + "/marburg_geodaten/data_raw/"
CREDIT = ("Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, "
          "Umwelt und Geologie (HLNUG), Gewässernetz 1:25.000, CC BY 4.0, Ausschnitt und Generalisierung. "
          "Gelände aus ATKIS DGM1, Hessen Geodatenmanagement, dl-de/zero-2-0, Kursraster. "
          "Station 24 aus dem Marburger Sensorprojekt.")
NAVY = "#123557"
BLUE = "#004899"
RUST = "#b43e1d"
PAPER = "#f3f6f9"
WHITE = "#ffffff"


def label(x, y, value, size=24, color=NAVY, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Noto Sans, sans-serif" '
            f'font-size="{size}" fill="{color}" font-weight="{weight}">{escape(value)}</text>')


def rect(x, y, w, h, color, stroke="none", sw=1):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


def save(name, title, description, w, h, parts, credit=CREDIT):
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           'role="img" aria-labelledby="name description">',
           f'<title id="name">{escape(title)}</title><desc id="description">{escape(description)}</desc>',
           f'<metadata>{escape(credit)}</metadata>', *parts, '</svg>']
    (OUT / (name + ".svg")).write_text("\n".join(svg)+"\n", encoding="utf-8")


def layers():
    # The same north-up 4 by 2.8 km window in EPSG:25832 for all layer views.
    x0, top, res = 482000, 5630500, 10
    dem = gdal.Open(RAW + "dgm_marburg_10m.tif")
    assert dem.GetGeoTransform() == (474000, res, 0, 5639000, 0, -res)
    a = dem.ReadAsArray(800, 850, 400, 280)
    assert a.min() > 0
    # Generalise for a small overview while retaining the actual 10 m cells in the detail.
    z = a.reshape(70, 4, 100, 4).mean((1, 3))
    colors = ['#fcf7e0','#f4eac5','#dce6c1','#c4dfbe','#acd6bc','#94cbba','#7abbba',
              '#66a7b0','#518d9e','#45768e','#3c6382','#304d70']
    steps = np.digitize(z, [185,195,205,220,235,250,265,280,300,320,350])
    paths = defaultdict(list)
    for i, row in enumerate(steps):
        x = 0
        for index, group in groupby(row):
            length = 8 * len(list(group))
            paths[index].append(f'M{x} {8*i}h{length}v8h-{length}z')
            x += length
    terrain = ''.join(f'<path fill="{colors[k]}" stroke="{colors[k]}" stroke-width=".45" d="{"".join(v)}"/>'
                      for k,v in sorted(paths.items()))
    ds = ogr.Open(RAW + 'marburg_basis.gpkg')
    layer = ds.GetLayerByName('gewaesser')
    assert layer.GetSpatialRef().GetAuthorityCode(None) == '25832'
    window = ogr.CreateGeometryFromWkt('POLYGON ((482000 5627700,486000 5627700,486000 5630500,482000 5630500,482000 5627700))')
    layer.SetSpatialFilter(window)
    water = defaultdict(list)
    for f in layer:
        g = f.GetGeometryRef().Intersection(window).Simplify(4)
        for seg in ([g] if g.GetGeometryName() == "LINESTRING" else list(g)):
            if seg.GetPointCount() < 2:
                continue
            path = "M"+"L".join(f"{(x-x0)/5:.1f} {(top-y)/5:.1f}" for x,y,*_ in seg.GetPoints())
            water[f['name'] == "Lahn"].append(path)
    rivers = ''
    for main, width in [(False, 2.8), (True, 6)]:
        path = ''.join(water[main])
        for ink, stroke in [(WHITE,width+2.4),(BLUE,width)]:
            rivers += f'<path d="{path}" fill="none" stroke="{ink}" stroke-width="{stroke}" stroke-linejoin="round"/>'
    save('marburg-gelaende','Geländehöhen in Marburg','Das Lahntal ist hell, höheres Gelände dunkler.',800,560,[terrain])
    save('marburg-gewaesser','Gewässer in Marburg','Die Lahn ist kräftig blau, andere Gewässer sind schmal gezeichnet.',800,560,[rivers])
    src, dst = osr.SpatialReference(), osr.SpatialReference()
    src.ImportFromEPSG(4326)
    dst.ImportFromEPSG(25832)
    src.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    east, north, _ = osr.CoordinateTransformation(src,dst).TransformPoint(8.772181,50.814287)
    cx, cy = (east-x0)/5, (top-north)/5
    i,j = int(cy/2),int(cx/2)
    detail = a[i-2:i+3, j-2:j+3]
    assert detail.shape == (5,5) and round(float(detail[2,2]),1) == 183.1
    return terrain, rivers, cx, cy, detail, colors


def models():
    terrain, rivers, x, y, data, colors = layers()
    stack = [rect(0,0,1670,772,PAPER)]
    for left, groups, title, caption in [
        (24, [rivers,terrain], "Höhenraster oben", "Das deckende Raster verdeckt die Linien."),
        (846, [terrain,rivers], "Gewässer oben", "Die Linien liegen über dem Höhenbild.")]:
        stack.extend([label(left,59,title,40,NAVY,700),f'<g transform="translate({left} 91)">',
                      *groups,'</g>',label(left,720,caption,34,BLUE,700)])
    save('marburg-stapel','Die Zeichenreihenfolge in demselben Ausschnitt',
         'In beiden Karten sind beide Layer eingeschaltet. Nur rechts liegen die Gewässer über dem Raster.',
         1670,772,stack)
    parts = [rect(0,0,1330,720,PAPER),label(30,48,"Marburg · Station und Gewässer",32,NAVY,700),
             label(865,48,"Höhenraster · 50 × 50 m",30,NAVY,700),
             '<g transform="translate(30 76)">',terrain,rivers,
             f'<path d="M{x} {y}l-76 -67H82" stroke="{NAVY}" stroke-width="3" fill="none"/>',
             rect(58,145,260,48,WHITE),label(73,178,'Firmaneiplatz',27,NAVY,700),
             f'<circle cx="{x}" cy="{y}" r="12" fill="{RUST}" stroke="white" stroke-width="4"/>',
             rect(14,490,152,58,WHITE),label(90,522,'500 m',22,NAVY,700,'middle'),rect(40,531,100,5,NAVY),
             rect(735,16,48,80,WHITE),label(759,45,'N',20,NAVY,700,'middle'),
             '<path d="M759 51l-12 34 12-6 12 6z" fill="#123557"/>','</g>',
             rect(30,671,42,6,BLUE),label(82,683,'Lahn',24,BLUE,700),label(165,683,'Gelände',23)]
    for k,color in enumerate(colors):
        parts.append(rect(342+k*27,663,27,21,color))
    parts.extend([label(326,683,'tief',21,NAVY,400,'end'),label(680,683,'hoch',21)])
    for i,row in enumerate(data):
        for j,value in enumerate(row):
            left, top = 865+j*87, 76+i*87
            color = ['#e1f1ef','#c6e7e1','#a3d8d1','#7cc4c1','#5eafba'][int(np.digitize(value,[182,182.5,183,183.5]))]
            parts += [rect(left,top,87,87,color,WHITE,2),
                      label(left+43,top+53,f'{value:.1f}'.replace('.',','),24,NAVY,700,'middle')]
    parts += [rect(1042,253,81,81,'none',RUST,6),label(868,560,'Eine Zelle misst 10 × 10 m.',25,NAVY,700),
              label(868,601,'Die Station liegt in der rot',24),label(868,637,'umrandeten Zelle. Ihre Zahl',24),
              label(868,673,'gibt die Geländehöhe in m an.',24)]
    save('marburg-modelle','Vom Stationspunkt zur Rasterzelle',
         'Der rote Punkt markiert den Firmaneiplatz. Der Ausschnitt rechts zeigt 25 Höhenwerte. '
         'In der Zelle der Station beträgt der Geländewert 183,1 Meter.',1330,720,parts)


def river():
    parts = [rect(0,0,1180,435,PAPER)]
    for n,(title,question) in enumerate([('Linie','Wo verläuft der Fluss?'),('Polygon','Welche Fläche bedeckt das Wasser?')]):
        x=24+n*580
        parts += [rect(x,22,552,388,WHITE),label(x+25,76,title,34,BLUE,700),
                  f'<g transform="translate({x+24} 100)">',rect(0,0,504,209,'#e1eedf')]
        banks = 'M0 115C105 112 101 5 192 14S303 164 368 128S419 33 504 27V92C443 92 449 175 372 189S237 84 194 76S102 188 0 170Z'
        center = 'M0 143C106 150 106 40 193 45S287 182 370 158S429 62 504 59'
        parts += [f'<path d="{banks}" fill="{"#8dc6eb" if n else "#c1d9e2"}" stroke="{BLUE if n else "none"}" stroke-width="4"/>']
        if not n:
            parts.append(f'<path d="{center}" fill="none" stroke="{BLUE}" stroke-width="7"/>')
        parts += ['</g>',label(x+22,369,question,25,NAVY,700)]
    save('flussmodelle','Ein Fluss, zwei Fragestellungen',
         'Schematischer Vergleich. Links der Verlauf als Linie, rechts die Fläche zwischen den Ufern als Polygon.',
         1180,435,parts,'GeoMOER · schematische Darstellung, keine Vermessung')


# The same six-by-four grid is used throughout the geometry comparison.
SCHEMA = 'GeoMOER · schematisches Lehrbeispiel, keine Messdaten'
FOREST = [(1, 1), (2, 3.5), (4, 3), (5.5, 1.5), (4, .5)]
GREEN = '#006c61'


def shape(d, stroke, width, fill='none', extra=''):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round" {extra}/>')


def coords(points):
    return 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in points)


def dot(x, y, r, color, outline=WHITE, stroke=3):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{outline}" stroke-width="{stroke}"/>'


def vector_shapes():
    # Coordinates are deliberately schematic. One grid unit equals 48 SVG units.
    examples = [
        ('punkt', 'Punkt', [(2, 3)], RUST, 'Ein Messort bei x = 2 und y = 3.'),
        ('linie', 'Linie', [(0, 1), (1, 2), (3, 1), (4, 3), (6, 2)], BLUE,
         'Fünf Stützpunkte bilden eine zusammenhängende Linie.'),
        ('polygon', 'Polygon', FOREST, GREEN,
         'Fünf Eckpunkte begrenzen die gefüllte Fläche. Der Rand führt zum ersten Punkt zurück.')]
    for kind, title, vertices, color, desc in examples:
        parts = [rect(0, 0, 376, 270, WHITE)]
        for x in range(7):
            xx = 40 + x * 48
            parts.extend([rect(xx, 30, 2, 192, '#d9e3ea'), label(xx, 251, str(x), 21, anchor='middle')])
        for y in range(5):
            yy = 222 - y * 48
            parts.extend([rect(40, yy, 288, 2, '#d9e3ea'), label(21, yy+7, str(y), 21, anchor='middle')])
        parts.extend([shape('M40 23V222H339', NAVY, 2),
                      label(52, 18, 'y', 21, weight=700), label(345, 231, 'x', 21, weight=700)])
        v = [(40+48*x, 222-48*y) for x, y in vertices]
        if kind == 'punkt':
            parts += [shape('M40 78H136V222', color, 3, extra='stroke-dasharray="6 6"'),
                      rect(157, 51, 101, 42, '#fff0e8'), label(207, 80, '(2 | 3)', 25, color, 700, 'middle')]
        elif kind == 'linie':
            parts.append(shape(coords(v), color, 7))
        else:
            parts.append(shape(coords(v)+'Z', color, 5, '#a4ddce'))
        for x, y in v:
            parts.append(dot(x, y, 13 if kind == 'punkt' else 8, color, WHITE, 3))
        save('vektor-'+kind, title+' im Koordinatengitter', desc, 376, 270, parts, SCHEMA)


def raster_examples():
    # The 4 × 4 examples on Unit 10, slide 9. Identical footprints and cell sizes.
    heights = [[210, 214, 219, 224], [205, 211, 217, 221], [201, 207, 213, 218], [198, 203, 209, 215]]
    classes = ['WWAS', 'WWAA', 'WAAS', 'WASS']
    land = {'W': ('#9ed0af', 'Wald'), 'A': ('#f4d184', 'Acker'), 'S': ('#d4c4e7', 'Siedlung')}
    scale = ['#eff8fb', '#cceae9', '#8cd2ce', '#47b0b2', '#187380', '#0b4b68']
    low, high = min(map(min, heights)), max(map(max, heights))
    for continuous in (True, False):
        parts = [rect(0, 0, 456, 408, WHITE)]
        for i in range(4):
            for j in range(4):
                if continuous:
                    value = heights[i][j]
                    k = round((value-low)/(high-low)*(len(scale)-1))
                    bg, fg = scale[k], WHITE if k >= 4 else NAVY
                else:
                    value = classes[i][j]
                    bg, fg = land[value][0], NAVY
                x, y = 68+j*80, 5+i*80
                parts += [rect(x, y, 80, 80, bg, WHITE, 2),
                          label(x+40, y+51, str(value), 31, fg, 700, 'middle')]
        # Match the cell discussed on the page across the two data types.
        parts += [rect(231, 88, 74, 74, 'none', WHITE, 6),
                  rect(231, 88, 74, 74, 'none', RUST, 4)]
        if continuous:
            for n, color in enumerate(scale):
                parts.append(rect(129+n*33, 357, 33, 24, color))
            parts += [label(118, 379, '198 m', 24, anchor='end'), label(338, 379, '224 m', 24)]
            save('raster-hoehen', 'Geländehöhen in Metern',
                 '16 Höhenwerte zwischen 198 und 224 Metern. Höhere Werte sind dunkler gefärbt.',
                 456, 408, parts, SCHEMA)
        else:
            for x, (key, (color, name)) in zip([10, 142, 275], land.items()):
                parts.extend([rect(x, 351, 35, 38, color), label(x+17, 378, key, 23, NAVY, 700, 'middle'),
                              label(x+43, 378, name, 23)])
            save('raster-klassen', 'Klassen der Landbedeckung',
                 'Gleiches Gitter mit den Klassen Wald, Acker und Siedlung. Die Farben haben keine Rangfolge.',
                 456, 408, parts, SCHEMA)


def forest_comparison():
    # One polygon, one extent. Apply a centre-in-polygon rule in both grids.
    ring = ogr.Geometry(ogr.wkbLinearRing)
    for x, y in FOREST + FOREST[:1]:
        ring.AddPoint_2D(x, y)
    polygon = ogr.Geometry(ogr.wkbPolygon)
    polygon.AddGeometry(ring)
    assert polygon.IsValid()
    for factor, title in [(0, 'Polygon'), (1, 'Grobes Raster'), (4, 'Feines Raster')]:
        parts = [rect(0, 0, 312, 216, WHITE), rect(6, 8, 300, 200, '#f4f6ed')]
        border = coords([(6+50*x, 208-50*y) for x, y in FOREST])+'Z'
        if factor:
            size = 50 / factor
            for row in range(4*factor):
                for col in range(6*factor):
                    pt = ogr.Geometry(ogr.wkbPoint)
                    pt.AddPoint_2D((col+.5)/factor, 4-(row+.5)/factor)
                    inside = polygon.Intersects(pt)
                    x, y = 6+col*size, 8+row*size
                    parts.append(rect(x, y, size, size, '#8bcdb9' if inside else '#f4f6ed', WHITE, 1))
                    if factor == 1:
                        parts.append(dot(x+size/2, y+size/2, 2.8, NAVY, stroke=0))
            parts.append(shape(border, GREEN, 2, extra='stroke-dasharray="6 4"'))
        else:
            parts.append(shape(border, GREEN, 4, '#8bcdb9'))
        parts.append(rect(6, 8, 300, 200, 'none', '#9cb2be', 1.4))
        save('wald-'+str(factor), 'Waldfläche · '+title,
             'Dieselbe Fläche im gleichen Ausschnitt. '+('Die grüne Fläche reicht bis zur Grenze.' if not factor else
             f'{6*factor} Spalten und {4*factor} Zeilen. Die gestrichelte Linie zeigt die ursprüngliche Grenze.'),
             312, 216, parts, SCHEMA)


def map_path(geometry, west, north, units):
    """Render an OGR geometry without changing aspect ratio, with north up."""
    if geometry.GetPointCount():
        points = [((east-west)/units, (north-y)/units) for east, y, *_ in geometry.GetPoints()]
        return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in points) + ('Z' if geometry.IsRing() else '')
    return ''.join(map_path(g, west, north, units) for g in geometry)


def lahn_maps(streams):
    # Both original line features in their entirety. All windows have the same dimensions.
    lahn = {f['quell_id']: f.GetGeometryRef().Clone() for f in streams if f['name'] == 'Lahn'}
    assert set(lahn) == {'27251', '28315'}
    assert lahn['27251'].Distance(lahn['28315']) < .01
    paths = {q: map_path(g.Simplify(38), 459000, 5643000, 60) for q, g in lahn.items()}
    for selected in lahn:
        parts = [rect(0, 0, 500, 600, '#f2f7fa')]
        for x in range(0, 500, 100):
            parts.append(rect(x, 0, 1, 600, '#dce8ee'))
        for y in range(0, 600, 100):
            parts.append(rect(0, y, 500, 1, '#dce8ee'))
        parts.extend(shape(d, WHITE, 14) for d in paths.values())
        for code in sorted(lahn, key=lambda x: x == selected):
            active = code == selected
            color = RUST if active else BLUE
            parts.append(shape(paths[code], color, 9 if active else 5))
        for code, x, y, target in [('28315', 216, 32, (259, 142)), ('27251', 125, 380, (365, 363))]:
            # Snap each leader to a vertex of the actual rendered line.
            vertices = [tuple(map(float, xy.split())) for xy in paths[code][1:].split('L')]
            dx, dy = min(vertices, key=lambda pt: (pt[0]-target[0])**2 + (pt[1]-target[1])**2)
            active = code == selected
            color = RUST if active else BLUE
            parts.extend([shape(f'M{x+62} {y+24}L{dx} {dy}', color, 2.5), dot(dx, dy, 6, color, WHITE, 1),
                          rect(x, y, 124, 48, color if active else WHITE, color, 2),
                          label(x+62, y+34, code, 29, WHITE if active else color, 700, 'middle')])
        parts.extend([label(61, 253, 'Lahn', 32, NAVY, 700),
                      label(61, 288, 'bei Marburg', 26),
                      label(454, 38, 'N', 23, NAVY, 700, 'middle'),
                      shape('M454 49L443 80L454 73L465 80Z', NAVY, 1, NAVY),
                      rect(32, 563, 5000/60, 5, NAVY), label(33, 549, '5 km', 24)])
        save('lahn-'+selected, 'Zwei Abschnitte der Lahn',
             'Die ausgewählte Linie '+selected+' ist breit und rotbraun markiert. '
             'Der Abschnitt 28315 reicht nach Nordwesten, der Abschnitt 27251 nach Süden.',
             500, 600, parts, CREDIT.split('Gelände')[0])


def coverage(streams):
    # Polygonise the raster validity mask. The outer rectangle also contains NoData cells.
    raster = gdal.Open(RAW+'dgm_marburg_10m.tif')
    mask = raster.GetRasterBand(1).GetMaskBand()
    assert raster.RasterXSize == raster.RasterYSize == 2000
    assert np.count_nonzero(mask.ReadAsArray()) == 1600200
    # A GDAL nodata mask alone has no geotransform. Attach the source grid before polygonising.
    grid = gdal.GetDriverByName('MEM').Create('', raster.RasterXSize, raster.RasterYSize, 1, gdal.GDT_Byte)
    grid.SetGeoTransform(raster.GetGeoTransform())
    grid.SetSpatialRef(raster.GetSpatialRef())
    grid.GetRasterBand(1).WriteArray(mask.ReadAsArray())
    memory = ogr.GetDriverByName('MEM' if int(gdal.VersionInfo()) >= 3110000 else 'Memory').CreateDataSource('footprints')
    layer = memory.CreateLayer('area', srs=raster.GetSpatialRef(), geom_type=ogr.wkbPolygon)
    gdal.Polygonize(grid.GetRasterBand(1), mask, layer, -1, [])
    window = (460000, 5648000, 50)
    footprints = [f.GetGeometryRef().Clone() for f in layer]
    assert round(sum(g.Area() for g in footprints)) == 160020000
    valid = ''.join(map_path(g.SimplifyPreserveTopology(15), *window) for g in footprints)
    streams.ResetReading()
    network = ''.join(map_path(f.GetGeometryRef().Simplify(48), *window) for f in streams)
    xmin, xmax, ymin, ymax = streams.GetExtent()
    assert 460000 < xmin < xmax < 500000 and 5608000 < ymin < ymax < 5648000
    frame = f'M{(xmin-460000)/50} {(5648000-ymax)/50}h{(xmax-xmin)/50}v{(ymax-ymin)/50}h{(xmin-xmax)/50}Z'
    parts = [rect(0, 0, 800, 816, WHITE),
             '<defs><pattern id="gap" width="13" height="13" patternUnits="userSpaceOnUse">'
             '<rect width="13" height="13" fill="#faf7ed"/>'
             '<path d="M-1 1L1 -1M0 13L13 0M12 14L14 12" stroke="#dac49e" stroke-width="2"/></pattern></defs>',
             rect(280, 180, 400, 400, 'url(#gap)'),
             shape(valid, GREEN, 1, '#9ed6c4', 'fill-rule="evenodd"'),
             shape(network, BLUE, 2.1),
             shape(frame, BLUE, 3.2, extra='stroke-dasharray="10 9"'),
             rect(280, 180, 400, 400, 'none', RUST, 5),
             label(95, 764, '5 km', 30, NAVY, 700), rect(95, 774, 100, 6, NAVY),
             label(728, 678, 'N', 28, NAVY, 700, 'middle'),
             shape('M728 690L715 735L728 725L741 735Z', NAVY, 2, NAVY)]
    save('marburg-ausdehnung', 'Ausdehnung von Gewässernetz und Höhenraster in Marburg',
         'Der gestrichelte Rahmen umfasst das Gewässernetz. Das Raster im rotbraunen Rahmen '
         'enthält grüne Bereiche mit gültigen Höhenwerten und schraffierte Bereiche ohne Messwert.',
         800, 816, parts, CREDIT.split('Station 24')[0])


def reserve_map(areas):
    # Reuse the WMS request grid (EPSG:25832, 476800,5632000,479600,5634400, 840 × 720).
    area, = [f for f in areas if f['quell_id'] == 'NSG:358']
    assert (area['name'], area['kategorie'], area['gebiets_nr']) == ('Lahnknie bei Michelbach', 'NSG', '1534026')
    g = area.GetGeometryRef()
    xmin, xmax, ymin, ymax = g.GetEnvelope()
    assert 476800 < xmin < xmax < 479600 and 5632000 < ymin < ymax < 5634400
    outline = map_path(g, 476800, 5634400, 2800/840)
    save('lahnknie-polygon', 'Lahnknie bei Michelbach als lokales Polygon',
         'Das Naturschutzgebiet NSG:358 im selben 2,8 mal 2,4 Kilometer großen Ausschnitt wie das WMS-Bild.',
         840, 720, [shape(outline, GREEN, 3.2, '#91d9bc', 'fill-rule="evenodd"')],
         'Darstellung auf der Grundlage von Daten des Hessischen Ministeriums für Landwirtschaft und Umwelt, '
         'Weinbau, Forsten, Jagd und Heimat (HMLU). Bereitgestellt durch das HLNUG. '
         'Teilmenge aus dem Marburger Kurspaket. Keine rechtsverbindliche Auskunft.')


def comparisons():
    data = ogr.Open(RAW+'marburg_basis.gpkg')
    streams = data.GetLayerByName('gewaesser')
    areas = data.GetLayerByName('schutzgebiete')
    assert all(l.GetSpatialRef().GetAuthorityCode(None) == '25832' for l in (streams, areas))
    vector_shapes()
    raster_examples()
    forest_comparison()
    lahn_maps(streams)
    coverage(streams)
    reserve_map(areas)


if __name__ == '__main__':
    gdal.UseExceptions()
    ogr.UseExceptions()
    models()
    river()
    comparisons()
