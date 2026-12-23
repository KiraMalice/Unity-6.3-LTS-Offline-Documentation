---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.ComputePointShadowMatricesAndCullingPrimitives.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.ComputePointShadowMatricesAndCullingPrimitives.html"
source_sha256: c7b9c254072d70c67a68faec15e32c00412de326d951b9ffcf4b2c1e9dd4915c
---

# [CullingResults](Rendering.CullingResults.md).ComputePointShadowMatricesAndCullingPrimitives

## Declaration

```csharp
public bool ComputePointShadowMatricesAndCullingPrimitives(int activeLightIndex,
CubemapFace cubemapFace,
float fovBias,
out Matrix4x4 viewMatrix,
out Matrix4x4 projMatrix,
out Rendering.ShadowSplitData shadowSplitData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| activeLightIndex | The index into the active light array. |
| cubemapFace | The cubemap face to be rendered. |
| fovBias | The amount by which to increase the camera FOV above 90 degrees. |
| viewMatrix | The computed view matrix. |
| projMatrix | The computed projection matrix. |
| shadowSplitData | The computed split data. |

### Returns

**bool**
If false, the shadow map for this light and cubemap face does not need to be rendered this frame.

### Description

Calculates the view and projection matrices and shadow split data for a point light.
