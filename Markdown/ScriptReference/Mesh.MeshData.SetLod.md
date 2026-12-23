---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.SetLod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.SetLod.html"
source_sha256: fa181be01c29da4c9cfab25991ffca71f639366648feb016eee757863e289baf
---

# [Mesh.MeshData](Mesh.MeshData.md).SetLod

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
| submesh | Submesh to set LOD for. |
| level | Level to set. |
| levelRange | Index range for the set LOD. |
| flags | Mesh LOD update flags. If set to DontValidateIndices, then index range validation is skipped. |

### Description

Set a Mesh LOD range for a given submesh and level of detail.
