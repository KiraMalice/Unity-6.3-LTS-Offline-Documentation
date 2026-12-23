---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.ComputeDirectionalShadowMatricesAndCullingPrimitives.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.ComputeDirectionalShadowMatricesAndCullingPrimitives.html"
source_sha256: 853df9b5fc1080b5b333334c0de64dba40911b4e4904a4fb1c241bc47f09bee0
---

# [CullingResults](Rendering.CullingResults.md).ComputeDirectionalShadowMatricesAndCullingPrimitives

## Declaration

```csharp
public bool ComputeDirectionalShadowMatricesAndCullingPrimitives(int activeLightIndex,
int splitIndex,
int splitCount,
Vector3 splitRatio,
int shadowResolution,
float shadowNearPlaneOffset,
out Matrix4x4 viewMatrix,
out Matrix4x4 projMatrix,
out Rendering.ShadowSplitData shadowSplitData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| activeLightIndex | The index into the active light array. |
| splitIndex | The cascade index. |
| splitCount | The number of cascades. |
| splitRatio | The cascade ratios. |
| shadowResolution | The resolution of the shadowmap. |
| shadowNearPlaneOffset | The near plane offset for the light. |
| viewMatrix | The computed view matrix. |
| projMatrix | The computed projection matrix. |
| shadowSplitData | The computed cascade data. |

### Returns

**bool**
If false, the shadow map for this cascade does not need to be rendered this frame.

### Description

Calculates the view and projection matrices and shadow split data for a directional light.

Additional resources: [ShadowSplitData](Rendering.ShadowSplitData.md).
