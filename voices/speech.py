"""Optional Python 3 command for the two HTTP voice examples."""
import http.client
import json
import os
from pathlib import Path
import sys
from urllib.parse import quote, urlsplit
import wave


def synthesize(provider, base, model, voice, output):
    url = urlsplit(base)
    local = url.hostname in {"127.0.0.1", "::1", "localhost"}
    if url.scheme != "https" and not (url.scheme == "http" and local):
        sys.exit("Use HTTPS or a local HTTP server.")
    if not url.hostname or url.username or url.password or url.query or url.fragment:
        sys.exit("Use a base URL without credentials, query or fragment.")
    text = sys.stdin.buffer.read().decode("utf-8")
    headers = {"Content-Type": "application/json"}
    if provider == "elevenlabs":
        key = os.getenv("ELEVENLABS_API_KEY")
        if not key:
            sys.exit("Set ELEVENLABS_API_KEY.")
        headers["xi-api-key"] = key
        path = "/text-to-speech/" + quote(voice, safe="") + "?output_format=pcm_24000"
        body = dict(model_id=model, text=text)
    elif provider == "openai":
        key = os.getenv("OPENAI_API_KEY")
        if key:
            headers["Authorization"] = "Bearer " + key
        path = "/audio/speech"
        body = dict(model=model, voice=voice, input=text, response_format="wav")
    else:
        sys.exit("Expected openai or elevenlabs.")

    # No redirects. Never print request headers, server messages or response bodies.
    client = http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection
    conn = client(url.hostname, url.port, timeout=120)
    try:
        conn.request("POST", url.path.rstrip("/") + path, json.dumps(body).encode(), headers)
        response = conn.getresponse()
        if response.status != 200:
            sys.exit(f"Speech request failed (HTTP {response.status}).")
        audio = response.read()
        if response.headers.get_content_type() in {"application/json", "text/html"}:
            sys.exit("Expected audio from the speech server.")
    finally:
        conn.close()
    if provider == "openai":
        Path(output).write_bytes(audio)
    else:
        with wave.open(output, "wb") as wav:
            wav.setparams((1, 2, 24000, 0, "NONE", "NONE"))
            wav.writeframes(audio)


if __name__ == "__main__":
    try:
        synthesize(*sys.argv[1:])
    except (http.client.HTTPException, OSError, ValueError):
        sys.exit("Speech request failed. Check the URL, connection and output folder.")
