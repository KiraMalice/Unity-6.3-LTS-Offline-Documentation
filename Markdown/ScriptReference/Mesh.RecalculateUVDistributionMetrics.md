---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.RecalculateUVDistributionMetrics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.RecalculateUVDistributionMetrics.html"
source_sha256: 237f03d32e06fbc2324f6680d14ed0a6e582e6405be7c40d692b1a162cad0610
---

# [Mesh](Mesh.md).RecalculateUVDistributionMetrics

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void RecalculateUVDistributionMetrics(float uvAreaThreshold);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uvAreaThreshold | The minimum UV area to consider. The default value is 1e-9f. |

### Description

Recalculates the UV distribution metrics of the Mesh from the vertices and uv coordinates.

The UV distribution metric can be used to calculate the desired mipmap level based on the position of the camera. It's important to call this function after procedurally generating meshes that have textures that use [Mip Map Streaming](../Manual/TextureStreaming.md).  
  
This function can also be used to update the UV distribution metric with an alternative uvAreaThreshold. The uvAreaThreshold can be used to ignore small UV areas from the UV distribution calculation; for example, you may wish to ignore a single texel colour used for a large triangle area. Unity will not consider the density of these areas when calculating mip selection, which may result in some colour tint due to lower mips being selected. The value depends on the texture resolution; for example, for a 256x256 texture, a single texel area would be (1/(256\*256)).  
  
Additional resources: [Mip Map Streaming](../Manual/TextureStreaming.md) [GetUVDistributionMetric](Mesh.GetUVDistributionMetric.md), [RecalculateUVDistributionMetric](Mesh.RecalculateUVDistributionMetric.md).
