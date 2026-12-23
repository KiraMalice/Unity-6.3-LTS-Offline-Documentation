---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelSettings-clearColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelSettings-clearColor.html"
source_sha256: 9586c25b99ba5b5c91468b55d0ef67bab72f0403ebe320a0cad2908dc2f53129
---

# [PanelSettings](UIElements.PanelSettings.md).clearColor

## Declaration

```csharp
public bool clearColor;
```

### Description

Determines whether the color buffer is cleared before the panel is rendered.

This is typically used when a RenderTexture is assigned to [PanelSettings.targetTexture](UIElements.PanelSettings-targetTexture.md).
Otherwise, if a camera already clears the color of the render target, avoid redundant clearing to optimize performance.
