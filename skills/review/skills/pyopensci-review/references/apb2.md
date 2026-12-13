# Check an installed apb2 release

Use this optional exercise for the ProteoBridge converter. It checks that an installed CLI can discover packaged rules and preserve values in a written result. Assess the public quickstart independently. A fixture found by searching the tests can make this exercise work even when a new user cannot run the tutorial.

Use a fresh scratch directory and the environment containing the target release. Start from the matching source revision. Check [the conversion guide](https://anndata-omics-bridge.github.io/apb2/conversion/) against that revision. For releases with the ProteoBench Custom example, locate the input and expectations in [the fixture directory](https://github.com/anndata-omics-bridge/apb2/tree/v0.1.4/tests/parserV2/data/pb_custom) and [CLI test](https://github.com/anndata-omics-bridge/apb2/blob/v0.1.4/tests/parserV2/test_pb_custom.py). These links illustrate 0.1.4. Adapt paths and expectations to the selected tag.

Copy the matching fixture `CustomFormat_DDA_quant_ions_test.txt` to `custom.txt` in scratch. Use the installed CLI there. This specific format requires no parameter file.

```sh
apb2 convert custom.txt peptidoform_ion --software pb_custom --output converted
```

Read back the file using the same environment. For the 0.1.4 fixture, check the 6 samples and 8,493 features. The first unmodified ion provides a direct comparison across all runs, including missing entries. Look up both axes by label so a change in ordering cannot hide a swapped value.

```python
import csv

import anndata
import numpy as np

with open("custom.txt", encoding="utf-8", newline="") as source:
    row = next(csv.DictReader(source, delimiter="\t"))

result = anndata.read_h5ad("converted.h5ad")
assert result.shape == (6, 8493)
assert row["Modified sequence"] == row["Sequence"]
ion = f"{row['Sequence']}/{row['Charge']}"
samples = list(row)[4:]
expected = [np.nan if row[key] == "NA" else float(row[key]) for key in samples]
observed = result[samples, [ion]].X[:, 0]
np.testing.assert_allclose(observed, expected, equal_nan=True)
```

For a negative check, repeat the conversion with `--software maxquant` and a fresh output basename. Check for a nonzero exit, an informative mismatch and absence of a misleading result. If a release supports different inputs, choose an equivalent documented failure. Report exactly which format and values were checked. Wider compatibility and performance claims need their own evidence.
