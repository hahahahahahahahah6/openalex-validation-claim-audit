# OpenAlex identifier claim audit

This offline tool audits documented openalex-identifier claims against Python source. It reads the root README and Markdown files under docs, excludes fenced blocks, and parses source without executing it. Inline code counts as prose.

## Usage

```sh
openalex-validation-claim-audit audit .
openalex-validation-claim-audit audit . --json --verbose --fail-on medium --ignore vendor/
python3 -m openalex_validation_claim_audit --version
```

The default threshold is high; the medium threshold also fails for test-only evidence. Exit status is 0 for pass, 2 for findings at the selected threshold, and 1 for usage or I/O errors. Ignore prefixes may be repeated.

## Findings

```
documented-openalex-validation-claim-false
documented-no-openalex-validation-claim-false
```

A positive claim without production evidence is high severity, or medium when only tests provide evidence. A negative claim contradicted by production evidence is high severity.

## Evidence

The audit recognizes calls to the idutils predicate and the listed generic call names, including resolved import aliases. The predicate returns a match object or None, and checks shape rather than registration. It recognizes seven entity types: works, authors, sources, institutions, concepts, publishers, and funders. Local definitions and rebound imports can shadow routes. Source under fixtures, docs, and examples is excluded; tests are counted separately.

## Limitations

A conversion call builds a resolver address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so a mistyped digit still passes the shape check.

Lowercase letters pass: w2741809807 is accepted.

A trailing space fails the shape check.

A trailing newline passes the shape check.

An embedded newline fails the shape check.

A leading space fails the shape check.

A resolver form is accepted: https://openalex.org/W2741809807 is accepted.

A trailing slash fails: https://openalex.org/W2741809807/ is rejected.

An empty string fails the shape check.

A single-character slip in the digits still passes the shape check.

A conversion call raises an error on invalid input instead of judging it.

Non-string input raises TypeError instead of judging.

Only the seven type letters pass: X2741809807 is rejected.

A website works-page address is rejected: https://openalex.org/works/W2741809807 is rejected.

An address with www is rejected: https://www.openalex.org/W2741809807 is rejected.

A bare number is rejected: 2741809807 is rejected.

A trailing query string fails: W2741809807?foo=1 is rejected.

A prefixed form is accepted: openalex:W2741809807 is accepted.

W000000 is accepted although no such work exists.

A trailing tab fails the shape check.

Five digits fail the shape check: W12345 is rejected.

Eleven digits fail the shape check: W12345678901 is rejected.

A normalizing call uppercases the identifier instead of judging it.

A normalization helper extracts an identifier and does not establish validity.

A scheme detection helper classifies possible schemes and does not establish validity.

The unofficial API client provides response models rather than an identifier predicate.

Response-model field checks concern API response fields.

A length check does not establish the full shape.

A digit check does not establish the full shape.

A prefix check does not establish the full shape.

Other identifier predicates judge their own shapes.

## Phrase hazards

```
validate openalex
```

The bare phrase above can describe a manual runbook step.

```
openalex validation
```

The bare phrase above can describe a roadmap feature.

```
openalex validator
```

The bare phrase above can describe a hosted web page.

```
openalex check
```

The bare phrase above can describe a field-presence lint rule.

```
check openalex
```

The bare phrase above can describe a manual runbook step.

```
verify openalex
```

The bare phrase above can describe a visual account confirmation.

```
openalex validation check
```

The bare phrase above can describe a field-presence check.

```
valid openalex
```

The bare phrase above can appear as example output.

```
openalex is valid
```

The bare phrase above can appear as example error text.

```
openalex is invalid
```

The bare phrase above can name a configuration flag or column.

```
openalex validity
```

The bare phrase above can describe a format without code.

```
openalex format validation
```

The bare phrase above can describe a shape-only check.

```
validate openalex format
```

The bare phrase above can name a specification section.

```
validate openalex id
```

The bare phrase above can describe a manual runbook step.

```
openalex id validation
```

The bare phrase above can describe a manual runbook step.

```
check openalex id
```

The bare phrase above can describe a manual runbook step.

```
verify openalex id
```

The bare phrase above can name a specification section.

```
openalex id check
```

The bare phrase above can name a reference-data checklist item.

```
openalex id validation check
```

The bare phrase above can describe a result from an external platform.

```
openalex id validator
```

The bare phrase above alone names a string without judging it.

```
openalex
```

The bare phrase above alone does not claim a judgement.

```
openalex id
```

The bare phrase above alone does not claim a judgement.

```
openalex.org
```

The bare phrase above alone does not claim a judgement.

```
www.openalex.org
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
digits
```

The bare phrase above alone does not claim a judgement.

```
prefix
```

The bare phrase above alone does not claim a judgement.

```
suffix
```

The bare phrase above alone does not claim a judgement.

## Matched phrases

```
validate openalex
validates openalex
validating openalex
openalex validation
openalex validations
openalex validator
openalex validation check
openalex check
check openalex
verify openalex
openalex verification
openalex is valid
openalex is invalid
valid openalex
invalid openalex
openalex validity
openalex format validation
validate openalex format
openalex length validation
openalex character validation
is valid openalex
is openalex valid
openalex validation library
openalex validation function
openalex validation tool
checks openalex
checking openalex
verifies openalex
verifying openalex
validate openalex id
validates openalex id
validating openalex id
openalex id validation
openalex id validations
openalex id validator
openalex id validation check
openalex id check
check openalex id
verify openalex id
openalex id verification
openalex id is valid
openalex id is invalid
valid openalex id
invalid openalex id
openalex id validity
openalex id format validation
validate openalex id format
is valid openalex id
is openalex id valid
openalex id validation library
no openalex validation
does not validate openalex
no openalex validator
no openalex validation check
does not support openalex validation
without openalex validation
openalex validation not supported
openalex validation not available
cannot validate openalex
cannot check openalex
does not check openalex
no openalex check
does not verify openalex
no openalex verification
openalex validation not implemented
does not validate openalex format
no openalex id validation
does not validate openalex id
no openalex id validator
openalex id validation not supported
cannot validate openalex id
does not verify openalex id
no openalex id verification
openalex id validation not implemented
```

```
openalex
openalex id
openalex.org
www.openalex.org
identifier
digits
prefix
suffix
```

## Differentiation

Fetching an OpenAlex entity over the network (the record-lookup family).

Reading an OpenAlex ID out of text or a document (the extraction family).

Checking whether a string is a well-formed ror string (the ror family).

Checking whether a string is a well-formed wikidata identifier string (the wikidata family).

Checking whether a string is a well-formed digital object identifier string (the doi family).

Checking whether a string is a well-formed handle-system string (the handle family).

Checking whether a string is a well-formed archival resource key (the ark family).

Checking whether a string is a well-formed uniform resource name (the urn family).

Checking whether a string is a well-formed preprint identifier string (the arxiv family).

Checking whether a string is a well-formed bare decimal integer string (the pmid family).

Checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

Checking whether a string is a well-formed text-content string (the istc family).

Checking whether a string is a well-formed science-resource string (the cstr family).

Checking whether a string is a well-formed authority-file string (the viaf family).

Checking whether a string is a well-formed authority record string (the gnd family).

Checking whether a string is a well-formed archive string (the hal family).

Checking whether a string is a well-formed software-heritage string (the swh family).

Checking whether a string is a well-formed research-resource string (the rrid family).

Checking whether a string is a well-formed six-letter classification string (the cfi family).

Checking whether a creditor-reference string is well-formed (the creditor-reference family).

Reading a classification string out of a document (the classification-code-extraction family).

Looking a string up by its classification code (the classification-code-lookup family).

Assigning a new classification code to a string (the classification-code-assignment family).

Checking whether input is checked at all (the generic validation family).

Checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the ISBN-validation family).

Checking whether a serial number passes the ISSN check digit (the ISSN-validation family).

Checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

Checking whether a universally unique identifier string is well-formed (the UUID-validation family).

Checking whether a version string is a well-formed semantic version (the semver-validation family).

Checking whether a hardware address string is well-formed (the MAC-address-validation family).

Checking whether a business identifier code string is well-formed (the BIC-validation family).

Checking whether a cron-expression string is well-formed (the cron-expression-validation family).

Turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

Checking whether anything runs on a schedule (the scheduled-execution family).

Checking whether a date string is well-formed (the date-validation family).

Checking whether a call times out (the timeout family).

Checking whether a payment is processed (the payment-processing family).

Reading a card number out of a document (the credit-card-extraction family).

Checking whether a user is authenticated (the auth family).

Hashing a password (the password-hashing family).

Generating a password (the password-generation family).

Encrypting a PDF (the PDF-encryption family).

Sending an email (the email-sending family).

Sending a text message (the SMS-sending family).

Reading data out of a document (the document-extraction family).

Scanning a barcode (the barcode-scanning family).

Checking whether an email address is well-formed (the email-validation family).

Checking whether a phone number is well-formed (the phone-validation family).

Checking whether a password is strong (the password-strength family).

Checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

Checking whether a card number is well-formed (the credit-card-validation family).

Checking whether a domain name is well-formed (the domain-validation family).

Checking whether a URL is well-formed (the URL-validation family).

Checking whether an IP address is well-formed (the IP-validation family).

Parsing JSON (the JSON-parsing family).

Matching a regular expression (the regex family).

Parsing a URL (the URL-parsing family).

Fetching a URL (the URL-fetching family).

Resolving a domain name (the DNS family).

Generating a barcode (the barcode-generation family).

Reading an account number out of a document (the account-extraction family).

Reading a vehicle identification number out of a document (the VIN-extraction family).

Decoding a vehicle identification number (the VIN-decoding family).

Looking up a vehicle identification number's history (the VIN-history-lookup family).

Checking whether a hex color string is well-formed (the hex-color-validation family).

Checking whether a researcher identifier string is well-formed (the ORCID-validation family).

Checking whether a name identifier string is well-formed (the ISNI-validation family).

Checking whether a chemical registry number string is well-formed (the CASRN-validation family).

Checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

Checking whether a securities identifier string is well-formed (the ISIN-validation family).

Looking up a securities identifier's record (the ISIN-record-query family).

Reading a securities identifier out of a document (the ISIN-extraction family).

Checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an OpenAlex ID).
Checking whether a device identifier string is well-formed (the IMEI-validation family).

Checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

Checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

Checking whether a music number string is well-formed (the ISMN-validation family).

Checking whether an audiovisual number string is well-formed (the ISAN-validation family).

Checking whether a release identifier string is well-formed (the GRid-validation family).

Checking whether a barcode number string is well-formed (the EAN-validation family).

Checking whether a serial number string is well-formed (the generic-serial-number family).

Checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

Looking up a financial instrument identifier's record (the FIGI-record-query family).

Reading a financial instrument identifier out of a document (the FIGI-extraction family).

Checking whether a recording code string is well-formed (the ISRC-validation family).

Checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

Checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

Checking whether a Tron address string is well-formed (the Tron-address-validation family).

Checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

Checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

Checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

Checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

Checking whether a private key string is well-formed (the private-key- validation family).

Looking up a balance or transactions on a block explorer (the block-explorer family).

Generating an address (the address-generation family).

Reading an address out of a document (the address-extraction family).

Confirming receipt of a payment (the payment-receipt family).

Reading a spreadsheet (the spreadsheet-reading family).

Generating a spreadsheet (the spreadsheet-generation family).

Reading a Word document (the Word-reading family).

Generating a Word document (the Word-generation family).

Reading a presentation (the presentation-reading family).

Generating a presentation (the presentation-generation family).

Extracting text from a PDF (the PDF-extraction family).

Generating a PDF (the PDF-generation family).

Merging PDFs (the PDF-merging family).

Splitting a PDF (the PDF-splitting family).

Rotating a PDF (the PDF-rotation family).

Filling a PDF form (the PDF-form-filling family).

Watermarking a PDF (the PDF-watermarking family).

Redacting a PDF (the PDF-redaction family).

Compressing a PDF (the PDF-compression family).

Annotating a PDF (the PDF-annotation family).

Checking whether a container number string is well-formed (the container-number-validation family).

Checking whether a library identifier string is well-formed (the ISIL-validation family).

Checking whether a ship number string is well-formed (the IMO-validation family).

Checking whether a subscriber identity string is well-formed (the IMSI-validation family).

Checking whether a tax identifier string is well-formed (the VATIN-validation family).

Checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

Checking whether a classification string is well-formed (the classification-validation family).

Checking whether a six-character classification string is well-formed (the CFI-validation family).

