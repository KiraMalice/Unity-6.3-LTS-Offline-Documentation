---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-pixelPerfect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-pixelPerfect.html"
source_sha256: 2fd4b6e8e9f2e52595606b3b34f05c60feb4601ea7ab4141fc6728d57b70c7c6
---

# [Canvas](Canvas.md).pixelPerfect

## Declaration

```csharp
public bool pixelPerfect;
```

### Description

Forces pixel alignment for elements in the canvas. It only applies when [Canvas.renderMode](Canvas-renderMode.md) is set to Screen Space.

Enabling pixelPerfect can make elements appear sharper and prevent blurriness. However, if many elements are scaled or rotated, or use subtle animated position or scaling, it may be advantageous to disable pixelPerfect, since the movement will be smoother without.
