---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelSettings-referenceResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelSettings-referenceResolution.html"
source_sha256: 54372c8a29d4850312a45746455153b344b851afde33e6ae2f44ed0d44e12b74
---

# [PanelSettings](UIElements.PanelSettings.md).referenceResolution

## Declaration

```csharp
public Vector2Int referenceResolution;
```

### Description

The resolution the UI is designed for.

If the screen resolution is larger than the reference resolution, Unity scales
the UI up in the Game view. If it's smaller, Unity scales the UI down.
Unity scales the UI according to the [PanelSettings.screenMatchMode](UIElements.PanelSettings-screenMatchMode.md).
