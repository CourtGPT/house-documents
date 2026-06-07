# House Documents

Scraper and archive for US House of Representatives XML documents including bills, resolutions, amendments, and roll call votes.

## Overview

This repository maintains a structured archive of House legislative documents in their original XML format, sourced from official House of Representatives publications.

## Data Sources

- **Primary**: [xml.house.gov](https://xml.house.gov)
- **Formats**: XML (Bill DTD, USLM schema)
- **Update Frequency**: Daily
- **License**: Public Domain

## Repository Structure

```
house-documents/
├── README.md
├── data/
│   ├── bills/
│   ├── resolutions/
│   ├── amendments/
│   ├── roll-call-votes/
│   └── committee-reports/
├── schemas/                    # Official DTDs/XSDs
│   ├── bill.dtd
│   ├── bill.xsd
│   └── uslm/
├── scripts/
│   ├── scrape-bills.py
│   ├── scrape-votes.py
│   └── parse-xml.py
└── .github/workflows/
    └── daily-scrape.yml
```

## XML Schemas

This repository includes official schemas from the House:

- **Bill DTD**: Document Type Definition for bills
- **Bill XSD**: XML Schema for bills
- **USLM**: United States Legislative Markup schema
- **Roll Call**: Vote recording schema

## Usage

```bash
git clone https://github.com/CourtGPT/house-documents.git
```

## Related Projects

- [us-code](https://github.com/CourtGPT/us-code)
- [congress-tracker](https://github.com/CourtGPT/congress-tracker)
- [caselaw-access](https://github.com/CourtGPT/caselaw-access)

## About CourtGPT

[CourtGPT](https://courtgpt.ai) - Open-source legal data tools. Follow us on [X @courtgpt](https://x.com/courtgpt).
