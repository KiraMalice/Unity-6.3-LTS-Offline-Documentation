---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetLod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetLod.html"
source_sha256: 854a7f04604265f048602b53801f689862d76cf8480071d3251eff4a25d3db83
---

# [Mesh](Mesh.md).GetLod

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public MeshLodRange GetLod(int subMeshIndex,
int levelIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| subMeshIndex | Sub-mesh index to get LOD from. |
| levelIndex | Level of detail to get range for. |

### Returns

**MeshLodRange**
Index range for the requested level of detail.

### Description

Gets a Mesh LOD range (index start and index count) for a given Mesh LOD.

Note that each Mesh LOD range is relative to the sub-mesh holding the LOD. See [MeshLodRange](MeshLodRange.md) for more information.
