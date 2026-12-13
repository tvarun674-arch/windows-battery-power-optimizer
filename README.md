# PowerSense

Estimate battery runtime using the median discharge slope across pairs at least two minutes apart. The example is synthetic. Run `python power.py --live 31` on an unplugged laptop for 30 minutes. Charging resets the estimate. The 15 percentage points/hour threshold is a heuristic. Recommendations leave system settings unchanged. Compare battery.csv under matched brightness and workload.

## Run locally

Use Python 3.12 in a virtual environment. Run from the repository root.

```powershell
python -m pip install -r requirements.txt
python -m unittest -v
python power.py
```

The Windows workflow runs on pushes, pull requests and manual dispatch. Check the Actions log for results.
