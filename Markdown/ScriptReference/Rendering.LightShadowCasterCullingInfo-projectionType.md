---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightShadowCasterCullingInfo-projectionType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightShadowCasterCullingInfo-projectionType.html"
source_sha256: 89e0cd570baf38332461605a8b0c0040d7d92f4894a1ecfd6c888eab9a20a8a6
---

# [LightShadowCasterCullingInfo](Rendering.LightShadowCasterCullingInfo.md).projectionType

## Declaration

```csharp
public Rendering.BatchCullingProjectionType projectionType;
```

### Description

The projection type of the shadow-casting light to be rendered. For example, directional light shadow-maps will have orthographic projection. Spot lights will usually have perspective projection, but you might want to implement orthographically-projected box-shaped spot lights in your scriptable renderer pipeline.
