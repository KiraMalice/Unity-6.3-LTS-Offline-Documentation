---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetBaseVertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetBaseVertex.html"
source_sha256: 37261c00b477fb8afe467bc5a04005bb87c155053d420b650f52ef10e52cb230
---

# [Mesh](Mesh.md).GetBaseVertex

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public uint GetBaseVertex(int submesh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| submesh | The sub-mesh index. See [subMeshCount](Mesh-subMeshCount.md). |

### Returns

**uint**
The offset applied to all vertex indices of this sub-mesh.

### Description

Gets the base vertex index of the given `sub-mesh`.

The base vertex can be used to achieve meshes that are larger than 65535 vertices while using 16 bit index buffers,
as long as each sub-mesh fits within its own 65535 vertex area. Alternatively, 32 bit index buffers can be used via [indexFormat](Mesh-indexFormat.md).  
  
Additional resources: [SetIndices](Mesh.SetIndices.md).
