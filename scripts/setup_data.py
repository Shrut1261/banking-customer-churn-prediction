"""Download the original public BankChurners CSV without committing raw data."""
import csv
import hashlib
import io
import json
from pathlib import Path
from urllib.request import Request, urlopen
import zipfile

URL = 'https://www.kaggle.com/api/v1/datasets/download/sakshigoyal7/credit-card-customers'
ROOT = Path(__file__).resolve().parents[1] / 'data'
REQUIRED = {'CLIENTNUM', 'Attrition_Flag', 'Customer_Age', 'Credit_Limit', 'Total_Trans_Amt'}

def main():
    try:
        with urlopen(Request(URL, headers={'User-Agent':'BankChurners-reproduction/1.0'}), timeout=90) as response:
            content = response.read(20 * 1024 * 1024)
        with zipfile.ZipFile(io.BytesIO(content)) as archive:
            files = [n for n in archive.namelist() if Path(n).name.lower() == 'bankchurners.csv']
            if len(files) != 1:
                raise ValueError('Expected one BankChurners.csv in the source archive')
            payload = archive.read(files[0])
        reader = csv.DictReader(io.StringIO(payload.decode('utf-8-sig')))
        if not REQUIRED.issubset(reader.fieldnames or []):
            raise ValueError('Source CSV has unexpected columns')
        rows = list(reader)
        if len(rows) != 10127 or {r['Attrition_Flag'] for r in rows} != {'Existing Customer', 'Attrited Customer'}:
            raise ValueError('Original dataset row count or target values changed')
    except Exception as error:
        raise SystemExit(f'Download/validation failed: {error}. Download BankChurners.csv from the linked Kaggle dataset manually; see REPRODUCIBILITY.md.') from error
    ROOT.mkdir(exist_ok=True)
    (ROOT/'BankChurners.csv').write_bytes(payload)
    (ROOT/'source.json').write_text(json.dumps({'source':URL,'rows':len(rows),'sha256':hashlib.sha256(payload).hexdigest()},indent=2)+'\n')
    print(f'Validated {len(rows)} original rows and wrote {ROOT / "BankChurners.csv"}.')

if __name__ == '__main__':
    main()
