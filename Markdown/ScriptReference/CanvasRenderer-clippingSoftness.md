---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CanvasRenderer-clippingSoftness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CanvasRenderer-clippingSoftness.html"
source_sha256: fd53521e8714807530a0df9e57bcae03972939201b59fa935b7ea5ae3391a9d9
---

# [CanvasRenderer](CanvasRenderer.md).clippingSoftness

## Declaration

```csharp
public Vector2 clippingSoftness;
```

### Description

The clipping softness to apply to the renderer.

Clipping softness is a linear alpha fade of clippingSoftness pixels. It gets passed to the shader through the \_MaskSoftnessX and \_MaskSoftnessY properties.
