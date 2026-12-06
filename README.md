# logistics-skill-descriptors

[![tests](https://github.com/philipp-gandolfi/logistics-skill-descriptors/actions/workflows/tests.yml/badge.svg)](https://github.com/philipp-gandolfi/logistics-skill-descriptors/actions/workflows/tests.yml)

**Skills a worker can take to the next employer need a shared description. logistics-skill-descriptors writes ten skills for two roles, customs broker and ocean export coordinator, as Rich Skill Descriptors in the Open Skills Management Tool's batch-import format, tied to their O*NET occupations, with a validator.**

Independent open-source project. Not affiliated with or endorsed by Credential Engine, Western Governors University or the U.S. Department of Labor. O*NET occupation codes from O*NET OnLine (CC BY 4.0).

Status: `alpha` · Apache 2.0 · Python 3.11–3.13 · standard library at runtime

## Try it in two minutes

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/philipp-gandolfi/logistics-skill-descriptors?quickstart=1)

**No install:** open a codespace, wait until the terminal is ready (about two minutes), then run `logistics-rsd demo`. A codespace runs on the free monthly hours of your own GitHub account.

With pip:

```sh
git clone https://github.com/philipp-gandolfi/logistics-skill-descriptors
cd logistics-skill-descriptors
python3 -m venv .venv && . .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e .
logistics-rsd demo
```

## What you will see

```text
43-5011.01  Ocean Export Coordinator  Shipment Handover Check
43-5011.01  Ocean Export Coordinator  Incoterms Cost Allocation
43-5011.01  Ocean Export Coordinator  Carrier Booking Reconciliation
43-5011.01  Ocean Export Coordinator  Transport Document Preparation
43-5011.01  Ocean Export Coordinator  Shipment Exception Escalation
43-5011.01  Ocean Export Coordinator  Freight Cost Accrual Matching
13-1041.08  Customs Broker            Tariff Classification with Escalation
13-1041.08  Customs Broker            Entry Data Consistency Check
13-1041.08  Customs Broker            Export Party Screening
43-5011.01  Ocean Export Coordinator  Letter of Credit Document Examination
10 skills, 0 problems
```

## The problem

Training pays when it builds capabilities people can use and take to another employer. In freight forwarding and customs much of the skill is learned on the job and described only in job ads. Colleges, employers and workforce funders cannot build a pathway around skills nobody has written down in a shared format.

## What it does

- `data/logistics-rsds.csv`: ten skills, each one sentence, in the column layout of OSMT's batch-import example, with keywords separated by semicolons, SOC groups and O*NET codes. Seven belong to the **ocean export coordinator** role, an alternate title under Freight Forwarders (43-5011.01); three to the **customs broker** (13-1041.08). Among them: a shipment handover check, Incoterms cost allocation, tariff classification with escalation, export party screening and letter-of-credit document examination.
- `logistics-rsd validate file.csv` checks the header, required fields, one-sentence statements, SOC and O*NET code formats and that each O*NET code sits inside its detailed occupation.

## Run the checks

```sh
pip install -e ".[test]" ruff==0.16.9 mypy==2.4.1
ruff check . && ruff format --check .
mypy
pytest -q
```

## Status: alpha

These describe abilities, not certifications: none of them stands for a license such as the U.S. customs broker license. Ten skills written from practice by one author; they have not been reviewed by an employer panel or published in the Credential Registry. The import has not yet been run against a live OSMT instance; the column layout follows OSMT's own example file.

## How this was built

Requirements, decision rules and acceptance criteria by Philipp Gandolfi. Implemented with AI coding assistants (Claude, ChatGPT); the model that builds a change never reviews it. Acceptance is based on the tests in this repository.

The review fields this project reports (problem, change, what to check, cost, comparison, review date) follow [progress-test](https://github.com/philipp-gandolfi/progress-test).

## Releases and security

Every release carries the wheel, the source archive, an SBOM and signed build provenance. Verify a download with `gh attestation verify <file> --repo philipp-gandolfi/logistics-skill-descriptors`. Report a security problem privately, see [SECURITY.md](SECURITY.md).

## License

Apache 2.0, see [LICENSE](LICENSE).
