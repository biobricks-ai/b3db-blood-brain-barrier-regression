import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from rdkit import Chem
import os

input_path = "download/B3DB_regression.tsv"
output_path = "brick/data.parquet"

def canonicalize_smiles(smiles):
    if not isinstance(smiles, str):
        return None
    mol = Chem.MolFromSmiles(smiles)
    if mol:
        return Chem.MolToSmiles(mol, canonical=True)
    return None

def build_brick():
    print(f"Reading {input_path}...")
    # It's a TSV
    df = pd.read_csv(input_path, sep='\t')
    
    print("Columns found:", df.columns.tolist())
    
    # Standardize column names to snake_case
    df.columns = [c.lower().replace(' ', '_').replace('-', '_') for c in df.columns]
    
    # Identify SMILES column
    # Usually named 'SMILES' or 'smiles'
    if 'smiles' in df.columns:
        print("Canonicalizing SMILES...")
        df['smiles'] = df['smiles'].apply(canonicalize_smiles)
        df = df.dropna(subset=['smiles'])
    else:
        print("Warning: No 'smiles' column found. Checking for alternatives...")
        # Check first few rows/cols to guess? 
        # For now, if no smiles, we might fail or continue.
        pass

    # Ensure output dir exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print(f"Writing {len(df)} records to {output_path}...")
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    print("Build complete.")

if __name__ == "__main__":
    build_brick()
