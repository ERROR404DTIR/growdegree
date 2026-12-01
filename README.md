# GrowDegree

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-blue)

<p align="center"><img src="assets/banner.svg" alt="GrowDegree animated banner" width="100%"></p>

GrowDegree converts a weather-station CSV into a thermal-time series. The calculation is explicit and repeatable, with crop thresholds supplied by the user rather than guessed by the program.

## Features
- Uses daily minimum and maximum temperatures from CSV.
- Supports a configurable base temperature and optional upper cap.
- Calculates daily and cumulative GDD values.
- Reports malformed rows with their source line numbers.

## Quick start
Python 3.10+; Python standard library only.

```bash
python3 main.py temperatures.csv --base 10 --upper 30
python3 main.py temperatures.csv --base 5 --json
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Input and output
CSV requires date,tmin,tmax columns. Temperatures use the same unit throughout; the tool does not infer Celsius or Fahrenheit.

## Scope
Growing-degree-day conventions vary by crop and region. Supply thresholds from an appropriate agronomic reference; the tool only performs the selected arithmetic.

## Layout
- `main.py` - command-line application.
- `tests/test_main.py` - synthetic regression tests.
- `assets/banner.svg` - lightweight animated project graphic.
- `.github/workflows/tests.yml` - automated test workflow.

## Contributing
Include a small synthetic fixture and an expected result with bug reports. Keep processing local and add regression tests for new behavior.

## License
MIT. See [LICENSE](LICENSE).

More projects and notes: [error404dt.ir](https://error404dt.ir).
