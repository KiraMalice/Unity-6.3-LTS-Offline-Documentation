---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.GetShadowCasterBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.GetShadowCasterBounds.html"
source_sha256: ba72b842761b266b7127de10db547b619ad1ce010d3bd053db6c483a64ee9961
---

# [CullingResults](Rendering.CullingResults.md).GetShadowCasterBounds

## Declaration

```csharp
public bool GetShadowCasterBounds(int lightIndex,
out Bounds outBounds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lightIndex | The index of the shadow-casting light. |
| outBounds | The bounds to be computed. |

### Returns

**bool**
True if the light affects at least one shadow casting object in the Scene.

### Description

Returns the bounding box that encapsulates the visible shadow casters. Can be used to, for instance, dynamically adjust cascade ranges.
