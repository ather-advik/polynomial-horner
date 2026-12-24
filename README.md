# polynomial-horner

Evaluate polynomial coefficients with Horner form and report operation count.

Category: Mathematics. Experimental educational software; AI assistance was used.

## Run

`python -m unittest discover -s tests -v`

From the repository root in PowerShell, run:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

Import the project-specific `solve` function from the package named in its source folder. The test file contains the verified reference input and expected result.
