# SWITCH-ZERO Legacy Diagnostic Harness

A small host-side HTTP test server that reuses only the general request/response and status-reporting ideas found in older projects. It is **not** a Switch entry point and does not attempt to exploit a browser, applet, USB interface, or Horizon service.

## Run

Requires Python 3.8+ and no third-party packages.

```sh
python server.py
```

Open these addresses on the same computer:

- `http://127.0.0.1:8765/` — project and safety scope
- `http://127.0.0.1:8765/health` — health check
- `http://127.0.0.1:8765/info` — basic request metadata

Stop with Ctrl+C. The server binds only to `127.0.0.1`; it does not listen on the LAN or the Switch network.

## Tests

From this directory:

```sh
python -m unittest -v
```

The tests use an ephemeral loopback port and synthetic HTTP requests. They do not connect to a console.

## Safety and limits

- No DNS server, traffic redirection, payload delivery, arbitrary file serving, or console communication.
- Only GET routes are implemented.
- Logs contain method, route, status, and a truncated User-Agent. Query strings, cookies, authorization values, and full request headers are not logged.
- This verifies ordinary HTTP request handling only. It provides no evidence of a vulnerability, firmware compatibility, native code execution, or Android boot capability.
