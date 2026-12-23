---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BillboardAsset.GetIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BillboardAsset.GetIndices.html"
source_sha256: 6213071f4899a1a44726ff5da1ebc3e2b582ef98dc83c23c5a07c9bfae1be654
---

# [BillboardAsset](BillboardAsset.md).GetIndices

[Switch to Manual](../Manual/class-BillboardAsset.md "Go to BillboardAsset Component in the Manual")

## Declaration

```csharp
public ushort[] GetIndices();
```

## Declaration

```csharp
public void GetIndices(List<ushort> indices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indices | The list that receives the array. |

### Description

Get the indices of the billboard mesh.

Billboard meshes are always made of triangles. Specify the index of each vertex (in the vertices array) for each triangle. The second overload guarantees no memory allocation happening if the list capacity is big enough to hold the data.  
  
Additional resources: [BillboardAsset](BillboardAsset.md), [SetIndices](BillboardAsset.SetIndices.md).
