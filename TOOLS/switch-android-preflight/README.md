# Switch Android SD Preflight

A read-only Python 3 host utility for checking the layout and metadata of an extracted SWITCH-ZERO SD-card bundle.

## Run

```sh
python preflight.py /path/to/SWITCH-ZERO
python -m unittest -v
```

A successful result means only `ready_for_manual_review`. It does not mean the Switch can boot Android or run this tool. The utility does not access the console, execute payloads, write to the SD card, alter partitions, or bypass boot security. The APK in the bundle remains an Android-phone companion only.
