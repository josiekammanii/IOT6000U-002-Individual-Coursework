"""Streamlit front end. Run: streamlit run app/streamlit_app.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent[1]))

import matplotlib.pyplot as plt
import streamlit as st

