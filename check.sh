set -e
python -m uvicorn app:app --port 8124 >/tmp/checklog 2>&1 &
pid=$!
trap 'kill "$pid"' EXIT
sleep 2
BASE_URL=http://127.0.0.1:8124 python client_check.py
BASE_URL=http://127.0.0.1:8124 node eval.js
