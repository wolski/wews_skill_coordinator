---
name: julia-package-development
description: Develop, test and debug Julia packages as an agent - Project.toml compat and test targets, a dev environment outside the repo, a persistent Julia session through the julia-repl MCP server (AgentREPL.jl) instead of repeated `julia` calls, Aqua.jl and JET.jl gates, verified StatsModels/DataFrames/closure pitfalls, and porting R functions against R reference outputs. Use when writing or changing Julia code, when `julia` commands or `Pkg.test()` are slow, when Aqua or JET report problems, or when porting R code to Julia.
---

# Julia package development

Every `julia` process pays for loading and compiling its packages: on a DataFrames/StatsModels package, `Pkg.test()` takes 1 to 1.5 minutes, nearly all of it start-up. Keep one session alive, gate with Aqua and JET, and check ports against the original's output.

## Installation

- Install with juliaup (`brew install juliaup`, `juliaup add release`), never a bare tarball
- The first `juliaup add` precompiles the standard library and can run for over 10 minutes. Run it in the background; before calling it hung, look for a `julia-temp-*` process (`ps aux | grep julia`)
- Revise.jl goes into the default environment (`julia -e 'using Pkg; Pkg.add("Revise")'`), so every session can load it whatever project is active

## Environments

The package's `Project.toml`:

- `[compat]` for every dependency, every test-only package and `julia` itself; Aqua fails without them
- Standard libraries carry the version of their Julia release: `LinearAlgebra = "1.13"` makes the package uninstallable on Julia 1.12 whatever `julia = "1.12"` says. Use the lowest supported version; Aqua only checks that an entry exists
- Test-only packages in `[extras]` and `[targets] test = [...]`, not in `[deps]`
- No `Manifest.toml` in git for a package (add it to `.gitignore`); applications commit theirs

A dev environment outside the repository, e.g. `~/.julia/environments/<pkg>-dev`:

```julia
using Pkg
Pkg.activate(joinpath(DEPOT_PATH[1], "environments", "mypkg-dev"))
Pkg.develop(path = "/abs/path/to/MyPkg")          # the package, tracked live
Pkg.add(["Aqua", "JET", "Test", "CSV", "JSON"])   # its test packages plus tools
```

Tools such as JET or Revise never go into the package's own `Project.toml`.

## Run code in one persistent session

If the `julia-repl` MCP server (AgentREPL.jl) is configured, its tools replace `julia -e` calls:

1. `activate` the dev environment
2. `eval`: `cd("/abs/path/to/MyPkg/test"); include("runtests.jl")` runs the suite in the session
3. After editing `src/`: `revise` (action `revise`), then `include("runtests.jl")` again
4. `reset` only after changing a struct's layout or when the session state is broken

Measured on a DataFrames/StatsModels package with 124 tests: 116 s for the first `include`, 9.6 s for the second.

- `eval` runs any Julia code with the user's permissions, outside the shell permission rules: never use it (or `run(...)` inside it) for anything those rules forbid, such as `sudo`, `ssh` or installs
- `Pkg.test()` stays the gate before a commit: it resolves the test environment from `[compat]` in a fresh process, which the session does not
- Without the server, put the whole check into one script and run it with one `julia --project=... script.jl`; never one `julia -e` per step

## Quality gates

Put Aqua in the test suite, so `Pkg.test()` runs it:

```julia
using Aqua
@testset "Aqua" begin
    Aqua.test_all(MyPkg)
end
```

Run JET from the dev environment or a throwaway one, not from the package's tests (it takes about a minute to precompile):

```julia
using JET, MyPkg
report = JET.report_package(MyPkg; target_modules = (MyPkg,))
isempty(JET.get_reports(report)) || exit(1)
```

What the two gates caught in practice:

- Aqua: no compat entry for `julia` or for the `[extras]` packages
- JET "local variable `x` is not defined" inside a closure: the closure assigns a name the enclosing function also assigns later, so both share one boxed variable. Its silent form is a wrong result, not an error. Prefer top-level functions with explicit arguments over nested ones; for a one-line closure, bind what it captures with `let`
- JET "no matching method `(::Colon)(::Int64, ::Nothing)`": `findfirst` can return `nothing`; assert `findfirst(...)::Int` or handle `nothing`

## Tests

- Wrap the whole file in one top-level `@testset`: a failing top-level testset throws at its end and skips every testset after it
- Compare result tables by joining on their keys, not by row order
- Read reference CSVs with `CSV.read(path, DataFrame; stringtype = String)`

## Verified pitfalls

Never build a StatsModels formula with `Core.eval(Meta.parse("@formula(...)"))`: any code in the string runs. `Meta.parse` alone does not work either, because Julia reads `A + B + A:B` as `(A + B + A):B`. Parse the string yourself, then build the terms:

```julia
rhs = (StatsModels.InterceptTerm{false}(), StatsModels.term(:A), StatsModels.InteractionTerm((StatsModels.term(:A), StatsModels.term(:B))))
schema = StatsModels.schema((StatsModels.term(:A), StatsModels.term(:B)), data, Dict(:A => StatsModels.DummyCoding(), :B => StatsModels.DummyCoding()))
f = StatsModels.apply_schema(StatsModels.FormulaTerm(StatsModels.ConstantTerm(0), rhs), schema, StatsModels.StatisticalModel)
X = StatsModels.modelcols(f.rhs, data)
```

- Always give the intercept term explicitly, `InterceptTerm{true}()` or `{false}()`
- Pass `StatisticalModel` to `apply_schema`: without it a design with no intercept loses the first level of its factor and gives wrong estimates; with it the columns match R's `model.matrix`

Treatment coding as in R: `DummyCoding()` hints for categorical columns; the reference level is the first sorted level.

DataFrames: `append!(df, part)` fails when a later `part` brings `missing` into a column that was `Float64` so far; use `append!(df, part; promote = true)`.

R semantics Julia does not share:

- `median` of an empty vector throws; R returns `NA`
- `log2` of a negative number throws `DomainError`; R returns `NaN`
- Strings sort by code point, like R's `sort(method = "radix")`, not like R's default locale `order()`
- Decide once where missing values are `missing` and where `NaN`, and convert at that boundary only

## Porting R code

1. Read the R source: `Rscript -e 'print(pkg::fun); print(pkg:::.internal_fun)'`
2. Write the reference outputs from a committed R script, plus `sessionInfo.txt`: `write.csv(x, path, row.names = FALSE, na = "")` keeps 15 significant digits
3. Port step by step, keeping R's names and result columns; where digits must match an R optimiser, port its algorithm (R's `optimize()` is Brent_fmin in `optimize.c`) instead of calling a Julia optimiser
4. Test against the references with `rtol = 1e-8`; an optimum of a flat likelihood can differ at about 1e-9, so loosen only that value
5. Edge cases come from the R data itself: features observed in one group, non-converging iterations, zero variances
