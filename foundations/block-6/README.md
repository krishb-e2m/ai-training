# Minimal MCP server
 
A Python MCP server (stdio) with one tool, `check_date_time(timezone)`, which returns the current date, time, weekday and UTC offset. The timezone is an IANA name and defaults to `Asia/Kolkata`.
 
Requires Python 3.10+. Run all commands from `foundations/block-6/`.
 
## Install
 
```bash
python -m pip install -r requirements.txt
```
 
## Run
 
```bash
python server.py
```
 
The server waits silently for an MCP client on stdin. Press Ctrl+C to stop it.
 
## Test with MCP Inspector (needs Node.js)
 
```bash
npx @modelcontextprotocol/inspector python server.py
```
 
Open the URL it prints, click **Connect**, go to **Tools**, then **List Tools**, and run `check_date_time`.
 