"""
Debug script to check actual similarity scores between keys
"""
import sys
import os
sys.path.append(os.path.join(os.getcwd(), "self_healing_agent"))

from core.sbsa_engine import SBSAEngine
import numpy as np

engine = SBSAEngine(threshold=0.0)  # No filtering

# Test keys
agent_keys = ["location", "unit"]
api_keys = ["geo_identifier", "temp_scale"]

print("Checking semantic similarity scores:\n")

# Get the vectors
agent_vecs = engine.model.encode(agent_keys, normalize_embeddings=True)
api_vecs = engine.model.encode(api_keys, normalize_embeddings=True)

# Compute similarity matrix
sim_matrix = np.dot(agent_vecs, api_vecs.T)

print("Similarity Matrix:")
print(f"{'':15} {' '.join([f'{k:15}' for k in api_keys])}")
for i, agent_key in enumerate(agent_keys):
    scores = [f"{sim_matrix[i][j]:.4f}" for j in range(len(api_keys))]
    print(f"{agent_key:15} {' '.join([f'{s:>15}' for s in scores])}")

print("\nBest matches:")
for i, agent_key in enumerate(agent_keys):
    best_idx = np.argmax(sim_matrix[i])
    best_score = sim_matrix[i][best_idx]
    print(f"  {agent_key:15} → {api_keys[best_idx]:15} (score: {best_score:.4f})")
