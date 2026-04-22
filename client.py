"""Python client for the Free AI Text API — pip install requests"""
import requests

BASE_URL = "https://theoxicew-obedience-text-api.hf.space"

def summarize(text):
    return requests.post(f"{BASE_URL}/summarize", json={"text": text}).json()

def sentiment(text):
    return requests.post(f"{BASE_URL}/sentiment", json={"text": text}).json()

def keywords(text):
    return requests.post(f"{BASE_URL}/keywords", json={"text": text}).json()

def translate(text, target="French"):
    return requests.post(f"{BASE_URL}/translate", json={"text": text, "target": target}).json()

def clean(text):
    return requests.post(f"{BASE_URL}/clean", json={"text": text}).json()
