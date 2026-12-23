---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowDrawingSettings-projectionType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowDrawingSettings-projectionType.html"
source_sha256: 168f060d7ccfbaa5d6dbb224292aef4ae6b8cb8357b86027629851046e9fe079
---

**Method group is Obsolete**

# [ShadowDrawingSettings](Rendering.ShadowDrawingSettings.md).projectionType

## Declaration

```csharp
Obsolete 

public Rendering.BatchCullingProjectionType projectionType;
```

### Description

The projection type of the shadow-casting light to be rendered. For example, directional light shadow-maps will have orthographic projection. Spot lights will usually have perspective projection, but you might want to implement orthographically-projected box-shaped spot lights in your scriptable renderer pipeline. This member variable is accessible later, in the culling process, when rendering the shadow map.

Additional resources: [BatchCullingProjectionType](Rendering.BatchCullingProjectionType.md) enum.
