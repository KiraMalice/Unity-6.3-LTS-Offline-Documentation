---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextElementExperimentalFeatures.SetRenderedText.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextElementExperimentalFeatures.SetRenderedText.html"
source_sha256: 9f7f55911257fd38c7ebb5636edff09eb5f857f5f2ff5e97b0634aae47e494f0
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ITextElementExperimentalFeatures](UIElements.ITextElementExperimentalFeatures.md).SetRenderedText

## Declaration

```csharp
public void SetRenderedText(string renderedText);
```

### Description

Setting this property will override the displayed text while preserving the original text value.

It is frequently employed to integrate third-party plugins available in the Unity Asset Store for text shaping purposes in combination with the [LanguageDirection](UIElements.LanguageDirection.md) property.
