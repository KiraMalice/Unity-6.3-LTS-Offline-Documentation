---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.Tetrahedralize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.Tetrahedralize.html"
source_sha256: 05b6a1de1f0ad44babc4003cb6459006c6ebf9fd1ae25924e42f371568c4090c
---

# [Lightmapping](Lightmapping.md).Tetrahedralize

## Declaration

```csharp
public static void Tetrahedralize(Vector3[] positions,
out int[] outIndices,
out Vector3[] outPositions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | An array of Light Probe positions. |
| outIndices | An array that Unity populates with updated Light Probe indices. |
| outPositions | An array that Unity populates with updated Light Probe positions. |

### Description

Calculates tetrahderons from positions using Delaunay Tetrahedralization.

This is an Editor-only method for visualizing the tetrahedrons that Unity uses for blending probe lighting.  
  
When you pass an array of Light Probe positions, Unity performs the same calculations as it does when regenerating the tetrahedrons, and populates the out parameters with the results of those calculations:  
  
`outIndices`: every four entries correspond to the vertices of a tetrahedron
`outPositions`: indexed in the same order as `outIndices`, containing the positions of the corresponding probes  
  
Unity considers Light Probes at the same position (within some tolerance) as duplicates, and does not include them in the tetrahedralization. When this happens, only the first element is included. As a result, `outPositions` might have fewer elements than `positions`.  
  
Note that this method does not cause Unity to update the tetrahedrons that it uses for Light Probes; use this method only for visualizing the results of such an operation.  
  
Additional resources: [LightProbes.Tetrahedralize](LightProbes.Tetrahedralize.md), [LightProbes.TetrahedralizeAsync](LightProbes.TetrahedralizeAsync.md), [Light Probes and Scene loading](../Manual/light-probes-and-scene-loading.md).
