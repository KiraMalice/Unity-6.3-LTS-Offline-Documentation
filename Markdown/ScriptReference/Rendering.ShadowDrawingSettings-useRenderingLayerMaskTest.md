---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowDrawingSettings-useRenderingLayerMaskTest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowDrawingSettings-useRenderingLayerMaskTest.html"
source_sha256: e7e3d74d59ec691145159ddec68804aeffd7b3db52838801c6e24bf6c01576ae
---

# [ShadowDrawingSettings](Rendering.ShadowDrawingSettings.md).useRenderingLayerMaskTest

## Declaration

```csharp
public bool useRenderingLayerMaskTest;
```

### Description

Set this to `true` to make Unity filter Renderers during shadow rendering. Unity filters Renderers based on the **Rendering Layer Mask** of the Renderer itself, and the **Rendering Layer Mask** of each shadow casting Light.

Additional resources: [Renderer.renderingLayerMask](Renderer-renderingLayerMask.md).
