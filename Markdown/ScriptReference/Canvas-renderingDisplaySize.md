---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-renderingDisplaySize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-renderingDisplaySize.html"
source_sha256: 45330b4e701c0532d52ca4031772de9929e0c84be0fbaf1ab85a4e179be5e47b
---

# [Canvas](Canvas.md).renderingDisplaySize

## Declaration

```csharp
public Vector2 renderingDisplaySize;
```

### Description

Provides the pixel dimensions of the display area where the UI canvas is rendered.

This size is typically determined by the Game view or the current screen resolution and is affected by the canvas's render mode, scaling, and display settings.

- **Screen Space - Overlay Canvases:** Corresponds directly to the screen resolution.
- **Screen Space - Camera Canvases:** Represents the screen area covered by the camera.
- **World Space Canvases:** The [RectTransform](RectTransform.md) width and height.
