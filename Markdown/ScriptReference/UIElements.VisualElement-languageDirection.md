---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-languageDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-languageDirection.html"
source_sha256: f9789d82e28db9ba5fd57b78d9e8010df9e5b441c30666ac9f074c179505939a
---

# [VisualElement](UIElements.VisualElement.md).languageDirection

## Declaration

```csharp
public UIElements.LanguageDirection languageDirection;
```

### Description

Indicates the directionality of the element's text. The value will propagate to the element's children.

Setting `languageDirection` to `RTL` can only get the basic RTL support like text reversal. To get
more comprehensive RTL support, such as line breaking, word wrapping, or text shaping, you must
enable [Advance Text Generator](../Manual/UIE-advanced-text-generator.md).
