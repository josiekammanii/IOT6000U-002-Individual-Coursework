"""Synthetic raw data in the same shape as the real FSA and HMLR files.

Used for tests and the public demo so that no real data is ever committed. 
Names and addressses are random placeholders, not real people.
"""
import numpy as np
import pandas as pd

DISTRICTS = ["E1","E2","E8","N1","N4","N16","SE1","SE3","SE15","SW2","SW9","W1K","W2","W6","NW1","NW5","EC1A",
             "CR0","SM3","UB5","RM3","EN3","KT4","IG1"]

def make_raw(seed=0,n_districts=len(DISTRICTS)):
    rng = np.random.default_rng(seed)
    fsa_rows,hmlr_rows = [],[]
    for i,d in enumerate(DISTRICTS[:n_districts]):
        n_rest = int(rng.integers(12,160))
        base_price = float(rng.uniform(3.5e5,1.5e6))
        for j in range(n_rest):
            "FHRSID": f"{i}{j}", "BusinessName": f"Demo Cafe {i}-{j}",
            "AddressLine1": f"{j} Example Street", "BusinessType":"Restaurant/Cafe/Canteen",
            "PostCode": f"{d} {rng.integers(1.9)}AB",
            hmlr_rows.append([f"HMLR-{i}-{j}",f"Name {i}-{j}",f"{j} Main St",d])

def make_raw(seed=0, n_districts=len(DISTRICTS)):
    for i,d in enumerate(DISTRICTS[:n_districts]):
        for j in range(n_rest):
            fsa_rows.append({
                "PostCode":f"{d} {rng.integers(1,9)}AB",
                "RatingValue": int(np.clip(rng.normal(4.4, 0.7),0,5)),
                "Lat": 51.5 + rng.normal(0,0.05), "Lon": -.01 + rng.normal(0,0.05)})
        # a few restaurants and unrated rows to exercise the cleaning step
        fsa_rows.append({"FHRSID": f"x{i}", "BusinessName": f"Demo Shop","AddressLine1": f"1 Shop Road", 
                         "BusinessType":"Retailers - other","Postcode": f"{d} 1AA", 
                         "RatingValue": 5, "Lat": 51.5, "Lon": -0.1})
        fsa_rows.append({"FHRSID": f"y{i}", "BusinessName": f"Demo Exempt","AddressLine1": f"2 Exempt Road", 
                         "BusinessType":"Restaurant/Cafe/Canteen","Postcode": f"{d} 2AA", 
                         "RatingValue": "AwaitingInspection", "Lat": 51.5, "Lon": -0.1})
        for j in range(int(rng.integers(15,120))):
            hmlr_rows.append([f"{{DEMO-{i}-{j}}}", int(rng.lognormal(np.log(base_price),0.3)),
                              "2025-03-01 00:00", f"{d} {rng.integers(1,9)}CD","F","N","L",
                              str(j), "", "DEMO ROAD","","LONDON","DEMO","GREATER LONDON", "A", "A"])
    return pd.DataFrame(fsa_rows), pd.DataFrame(hmlr_rows)