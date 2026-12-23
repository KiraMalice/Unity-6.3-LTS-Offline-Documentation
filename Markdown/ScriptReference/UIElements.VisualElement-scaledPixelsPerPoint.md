---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-scaledPixelsPerPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-scaledPixelsPerPoint.html"
source_sha256: e26ba493b00ed5d048c6b1f2f0dbda8e9a1da801325fd250795eb66caef51a2e
---

# [VisualElement](UIElements.VisualElement.md).scaledPixelsPerPoint

## Declaration

```csharp
public float scaledPixelsPerPoint;
```

### Description

Return the resulting scaling from the panel that considers the screen DPI and the customizable scaling factor, but not the transform scale of the element and its ancestors.
See Panel.scaledPixelsPerPoint.
This should only be called on elements that are part of a panel.
