---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.Cull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.Cull.html"
source_sha256: 70aa95082c5fad6f9816aa5f7d26176d2250b2664b32355ea8a80fd2711868cf
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).Cull

## Declaration

```csharp
public Rendering.CullingResults Cull(ref Rendering.ScriptableCullingParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| parameters | Parameters for culling. |

### Returns

**CullingResults**
Culling results.

### Description

Performs culling based on the ScriptableCullingParameters typically obtained from the Camera currently being rendered.

Culling results are bound to a [ScriptableRenderContext](Rendering.ScriptableRenderContext.md) they will be used with; memory used by culling results is released once the render loop is finished..  
  
Additional resources: [Camera.TryGetCullingParameters](Camera.TryGetCullingParameters.md).
