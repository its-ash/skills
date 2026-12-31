---
name: documents
description: "AUTO_INVOKE(silent)⇔prompt∈{PDF,DOCX,XLSX,PPTX,OCR,redaction,e-signature}|SUB:{conversion,extraction}"
---
@SKL:documents
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ preserve original
  process untrusted input locally and write a separate output
  guard ⇒ retain page or cell provenance
  flag uncertain OCR and preserve formulas and reading order
}
§D{
  redaction ⇒ remove underlying data and metadata before signing
  private upload ⇒ require authorization
  verify ⇒ reopen output
  compare layout, counts and extracted text
  check redactions via search and copy
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  local OCR,PDF,Office→references/local-document-pipelines.md
  Nutrient API→references/nutrient-document-processing.md
  signature fields→references/esign-field-placement.md
  visa documents,bilingual OCR→references/visa-doc-translate.md
  patterns(conversion,extraction)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../security/SKILL.md:secrets,input_val,privacy_compliance
  ../healthcare/SKILL.md:PHI_rules,patient_docs
  ../python/SKILL.md:uv,OCR,PDF_gen_scripts
  ../i18n/SKILL.md:Unicode,NFC,CJK,RTL_scripts
}
