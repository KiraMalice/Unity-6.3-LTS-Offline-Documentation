---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.DrawingSettings-lodCrossFadeStencilMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.DrawingSettings-lodCrossFadeStencilMask.html"
source_sha256: 96935eddc0f81d2ff6e07a6668c3a40fa6c9411ec637f7c875d8378e2835a351
---

# [DrawingSettings](Rendering.DrawingSettings.md).lodCrossFadeStencilMask

## Declaration

```csharp
public int lodCrossFadeStencilMask;
```

### Description

32-bit stencil bits for LOD Cross Fade Dithering with Stencil type.

In the draw calls of the objects which are not cross-facing with stencil type, this value should be set to zero, which disables LOD Cross Fade Dithering with Stencil type.
