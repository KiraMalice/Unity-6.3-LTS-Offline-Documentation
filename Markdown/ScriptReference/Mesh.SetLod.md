---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetLod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetLod.html"
source_sha256: 067bf567adf6c8cdb71de5a9f022ae62f0f0997eb342577cd14eefb5ba9dc79c
---

# [Mesh](Mesh.md).SetLod

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetLod(int submesh,
int level,
MeshLodRange levelRange,
Rendering.MeshUpdateFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| subMeshIndex | Sub-mesh to set LOD for. |
| level | Level to set. |
| levelRange | Range for the set LOD. |
| flags | Mesh update flags. If set to DontValidateIndices, then index range validation is skipped. |

### Description

Sets a Mesh LOD range (index start and index count) for a given sub-mesh and level of detail.

Note that the Mesh LOD range should be relative to the sub-mesh holding the LOD. See [MeshLodRange](MeshLodRange.md) for more information.
