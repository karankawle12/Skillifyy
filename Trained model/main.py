import os
import joblib
import numpy as np
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

# This finds the directory where main.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load the files directly from BASE_DIR (No 'models' folder needed!)
U = joblib.load(os.path.join(BASE_DIR, 'svd_U.pkl'))
sigma = joblib.load(os.path.join(BASE_DIR, 'svd_sigma.pkl'))
Vt = joblib.load(os.path.join(BASE_DIR, 'svd_Vt.pkl'))
item_mapping = joblib.load(os.path.join(BASE_DIR, 'item_mapping.pkl'))
user_mapping = joblib.load(os.path.join(BASE_DIR, 'user_mapping.pkl'))

# Create the reverse lookup
user_to_idx = {v: k for k, v in user_mapping.items()}

@app.get("/recommend/{user_id}")
async def get_recommendation(user_id: int):
    idx = user_to_idx.get(user_id)
    if idx is None:
        return {"error": "Student ID not found"}

    # Recommendation math
    user_row = np.dot(np.dot(U[idx, :], sigma), Vt)
    top_indices = np.argsort(user_row)[::-1][:5]
    
    recs = []
    for item_idx in top_indices:
        recs.append({
            "item_id": str(item_mapping[item_idx]),
            "score": float(user_row[item_idx])
        })
         
    return {"user_id": user_id, "recommendations": recs}