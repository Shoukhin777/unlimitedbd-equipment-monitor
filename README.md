# UnlimitedBD Equipment Monitor

Created and owned by Shoukhin.

Perform bounded operator-authorized HTTPS health checks for network equipment with per-device timing, expected HTTP status and optional certificate trust configuration.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

The fixture makes no network requests. Use --probe only with explicitly authorized equipment origins and valid TLS certificates.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Symbolic labels, explicit approved HTTPS origins and simple fixed health paths; fixture observations or opt-in network checks.

Output: Per-device reachability status and observed latency without response bodies.

Limitations: Vendor-neutral HTTPS only, not a Xiaomi/Aruba proprietary API or network scanner. No login, credential discovery, redirect following or changes. Authorized device endpoints must be configured explicitly.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#EquipmentMonitoring #Https #HealthCheck #Networking #Observability #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
