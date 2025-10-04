#!/usr/bin/env python3
import os, json, sys, urllib.request

API = os.environ.get("GEMINI_API_KEY")
if not API:
    sys.exit("Set GEMINI_API_KEY")

MODEL = "gemini-2.5-flash"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

prompt = input("> ")
while(prompt != ""):
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    data = json.dumps(payload).encode()

    req = urllib.request.Request(
        URL, data=data,
        headers={"Content-Type": "application/json", "x-goog-api-key": API},
    )
    with urllib.request.urlopen(req) as r:
        resp = json.load(r)

    print(resp["candidates"][0]["content"]["parts"][0]["text"])
    prompt = input("> ")