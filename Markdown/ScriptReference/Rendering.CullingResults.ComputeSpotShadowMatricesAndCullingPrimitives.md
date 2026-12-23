---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.ComputeSpotShadowMatricesAndCullingPrimitives.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.ComputeSpotShadowMatricesAndCullingPrimitives.html"
source_sha256: ef99a5550e3539cb59447c8cb1768d3235fa095977bc4bae101563cfa2bdce84
---

# [CullingResults](Rendering.CullingResults.md).ComputeSpotShadowMatricesAndCullingPrimitives

## Declaration

```csharp
public bool ComputeSpotShadowMatricesAndCullingPrimitives(int activeLightIndex,
out Matrix4x4 viewMatrix,
out Matrix4x4 projMatrix,
out Rendering.ShadowSplitData shadowSplitData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| activeLightIndex | The index into the active light array. |
| viewMatrix | The computed view matrix. |
| projMatrix | The computed projection matrix. |
| shadowSplitData | The computed split data. |

### Returns

**bool**
If false, the shadow map for this light does not need to be rendered this frame.

### Description

Calculates the view and projection matrices and shadow split data for a spot light.

Additional resources: [ShadowSplitData](Rendering.ShadowSplitData.md).
