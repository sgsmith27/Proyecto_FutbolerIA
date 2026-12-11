"""Auditoría estática de notebooks para publicación (sin ejecutar entrenamientos)."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
expected = [
    '01_datos_y_protocolo.ipynb',
    '02_mlp_futbolerIA.ipynb',
    '03_lstm_futbolerIA.ipynb',
    '04_cnn_exploracion_dataset.ipynb',
    '05_cnn_preprocesamiento_dataset.ipynb',
    '06_cnn_resnet18_futbolerIA.ipynb'
]
for name in expected:
    p = root / 'notebooks' / name
    nb = json.loads(p.read_text(encoding='utf-8'))
    assert nb['nbformat'] == 4
    assert any(c.get('cell_type') == 'code' for c in nb['cells'])
    assert any(c.get('cell_type') == 'markdown' for c in nb['cells'])
    print(f'OK: {name} ({len(nb["cells"])} celdas)')
print('Auditoría estática superada. Esta prueba no sustituye la ejecución en Colab.')
