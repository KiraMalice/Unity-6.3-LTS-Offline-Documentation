---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetLod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetLod.html"
source_sha256: 3235761f3b2fe9116076a8f36aad0450fe49ac4d77fe7b78dc47673dbeb9f9ee
---

# [Mesh.MeshData](Mesh.MeshData.md).GetLod

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public MeshLodRange GetLod(int submesh,
int level);
```

### Parameters

| Parameter | Description |
| --- | --- |
| submesh | Sub-mesh index to get LOD from. |
| level | Level of detail to get range for. |

### Returns

**MeshLodRange**
Index range for the requested level of detail.

### Description

Gets a Mesh LOD range (index start and index count) for a given Mesh LOD.
