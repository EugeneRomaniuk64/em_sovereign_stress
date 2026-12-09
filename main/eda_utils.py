import pandas as pd

def tidy_bl_data(raw):
    """
    Tidy the Bloomberg data by removing unnecessary rows and transforming it into a proper panel format.
    
    Parameters:
    df (pd.DataFrame): The raw Bloomberg data.
    
    Returns:
    pd.DataFrame: The tidied data.
    """
    
    f_row = raw.index[raw[0] == 'Dates'][0] # Find the index of the row where the first column is 'Dates'
    t_row = f_row - 2 # The row containing index names
    
    fields = raw.iloc[f_row]
    meta = raw.iloc[t_row]
    body = raw.iloc[f_row + 1:]

    dates = pd.to_datetime(pd.to_numeric(body[0], errors='coerce'), unit='D', origin='1899-12-30') # 1899-12-30 is the origin for Excel serial date numbers

    starts = [c for c in raw.columns if str(meta[c]).endswith(' Index')]
    ends = starts[1:] + [raw.shape[1]]

    blocks = []
    for s, e in zip(starts, ends):
        cols = [c for c in range(s, e) if pd.notna(fields[c]) and fields[c] != "Dates"]
        df = body[cols].apply(pd.to_numeric, errors="coerce")
        df.columns = fields[cols]
        df.insert(0, "date", dates)
        df.insert(1, "ticker", meta[s])
        df.insert(2, "name", meta[s + 1])
        df.insert(3, "country", meta[s + 2])
        blocks.append(df)

    out = pd.concat(blocks, ignore_index=True)
    out.columns.name = None
    
    return out.dropna(subset=["date"])



