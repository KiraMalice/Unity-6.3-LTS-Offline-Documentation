---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextElement.MarkDirtyText.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextElement.MarkDirtyText.html"
source_sha256: c13eabdb264aa63d68108ea1f34300aa462eb20da55f1d6029c595c670f046e9
---

# [TextElement](UIElements.TextElement.md).MarkDirtyText

## Declaration

```csharp
public void MarkDirtyText();
```

### Description

Marks that the [TextElement](UIElements.TextElement.md) forces a layout and repaint.

Call this method if you modify assets that influence text generation at runtime,
such as a [FontAsset](TextCore.Text.FontAsset.md).
