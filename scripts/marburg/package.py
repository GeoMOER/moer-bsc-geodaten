"""Make the student ZIP from a prepared Marburg data snapshot (see README)."""
import argparse
import os
from pathlib import Path
import shutil
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

from qgis.core import (
    QgsApplication, QgsCoordinateReferenceSystem, QgsCoordinateTransform, QgsFeature,
    QgsField, QgsGeometry, QgsLineSymbol, QgsMarkerSymbol, QgsPalLayerSettings, QgsProject,
    QgsTextBufferSettings, QgsTextFormat, QgsVectorFileWriter, QgsVectorLayer,
    QgsVectorLayerSimpleLabeling,
)
from qgis.PyQt.QtCore import QMetaType
from qgis.PyQt.QtGui import QColor

FILES = (
    'data_raw/marburg_basis.gpkg', 'data_raw/dgm_marburg_10m.tif',
    'data_raw/gbif_feuersalamander_marburg.csv', 'data_raw/gbif_feuersalamander_marburg.csvt',
    'ersatz/wms_schutzgebiete.png', 'ersatz/klassifizierung_intervalle.png',
    'ersatz/klassifizierung_quantile.png', 'unit14_start.qgz',
    *(f'ersatz/unit{i}_results.gpkg' for i in range(11, 15)),
)


def add_station(path):
    # Marburger Sensorprojekt, Station 24, as documented in Unit 09.
    lon = 8.772181
    lat = 50.814287
    point = QgsGeometry.fromWkt(f'POINT ({lon} {lat})')
    project = QgsProject.instance()
    point.transform(QgsCoordinateTransform(QgsCoordinateReferenceSystem('EPSG:4326'),
                                           QgsCoordinateReferenceSystem('EPSG:25832'), project))
    layer = QgsVectorLayer('Point?crs=EPSG:25832', 'firmaneiplatz', 'memory')
    layer.dataProvider().addAttributes([QgsField('name', QMetaType.Type.QString),
                                        QgsField('station', QMetaType.Type.Int)])
    layer.updateFields()
    feature = QgsFeature(layer.fields())
    feature.setAttributes(['Firmaneiplatz', 24])
    feature.setGeometry(point)
    assert layer.dataProvider().addFeatures([feature])[0]
    options = QgsVectorFileWriter.SaveVectorOptions()
    options.driverName = 'GPKG'
    options.layerName = layer.name()
    options.actionOnExistingFile = QgsVectorFileWriter.CreateOrOverwriteLayer
    result = QgsVectorFileWriter.writeAsVectorFormatV3(layer, str(path), project.transformContext(), options)
    assert result[0] == QgsVectorFileWriter.NoError, result
    station = QgsVectorLayer(f'{path}|layername=firmaneiplatz', 'firmaneiplatz', 'ogr')
    assert station.isValid() and station.featureCount() == 1
    marker = QgsMarkerSymbol.createSimple(dict(name='circle', color='#d51b40', size='4',
                                                outline_color='white', outline_width='0.5'))
    station.renderer().setSymbol(marker)
    labels = QgsPalLayerSettings()
    labels.fieldName = 'name'
    labels.dist = 3
    fmt = QgsTextFormat()
    fmt.setSize(11)
    fmt.setColor(QColor('#81112b'))
    halo = QgsTextBufferSettings()
    halo.setEnabled(True)
    halo.setSize(0.9)
    fmt.setBuffer(halo)
    labels.setFormat(fmt)
    station.setLabeling(QgsVectorLayerSimpleLabeling(labels))
    station.setLabelsEnabled(True)
    _, error = station.saveStyleToDatabaseV2('Station 24', 'Marburger Sensorprojekt', True, '')
    if error:
        raise RuntimeError(error)
    rivers = QgsVectorLayer(f'{path}|layername=gewaesser', 'gewaesser', 'ogr')
    rivers.renderer().setSymbol(QgsLineSymbol.createSimple(dict(line_color='#0073bf', line_width='0.4')))
    _, error = rivers.saveStyleToDatabaseV2('Gewässer', 'Gewässernetz HLNUG', True, '')
    if error:
        raise RuntimeError(error)


def package(source, dest):
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)/'marburg_geodaten'
        for name in FILES:
            (base/name).parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(source/name, base/name)
        add_station(base/'data_raw/marburg_basis.gpkg')
        (base/'documentation').mkdir()
        for template in Path(__file__).with_name('templates').glob('*.txt'):
            folder = base if template.name == 'README.txt' else base/'documentation'
            (folder/template.name).write_text(template.read_text(encoding='utf-8'),
                                               encoding='utf-8-sig', newline='\r\n')
        with ZipFile(dest, 'w', compression=ZIP_DEFLATED) as archive:
            for folder in ('data_output', 'figures'):
                archive.mkdir('marburg_geodaten/' + folder + '/')
            for path in sorted(base.rglob('*')):
                if path.is_file() and (path.name.endswith('.txt') or str(path.relative_to(base)) in FILES):
                    archive.write(path, path.relative_to(tmp))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('zip', type=Path)
    args = parser.parse_args()
    QgsApplication.setPrefixPath(os.environ.get('QGIS_PREFIX_PATH', '/usr'), True)
    app = QgsApplication([], False)
    app.initQgis()
    package(args.source, args.zip)
