---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrueTypeFontImporter-shouldRoundAdvanceValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrueTypeFontImporter-shouldRoundAdvanceValue.html"
source_sha256: e287358ffcd427fe2383c5df02ced6f76abe0d44385f621020aa1bc6861d1cd3
---

# [TrueTypeFontImporter](TrueTypeFontImporter.md).shouldRoundAdvanceValue

## Declaration

```csharp
public bool shouldRoundAdvanceValue;
```

### Description

Set this property to true if you want to round the internal advance width of the font to the nearest integer.

When positioning characters, the cumulated error induced by a rounded advance width may cause the spacing between characters to look inconsistent. Note that the integer [CharacterInfo.advance](CharacterInfo-advance.md) is always rounded to the nearest integer, independently of this flag.
