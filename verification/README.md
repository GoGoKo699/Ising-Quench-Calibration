# Finite verification

Use Python 3.10 or later with NumPy. In the repository root run

```sh
python3 verification/verify.py
```

The check integrates the logarithmic survival of a finite pulse sequence, tests the exact schedule duration for several calibration widths and evolves the scaled two-level crossing directly. A successful run ends with `OK`. The assertions in [the script](verify.py) apply to the displayed finite cases. The general statements require the [proof](../science/result.md).
