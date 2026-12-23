---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetIndexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetIndexCount.html"
source_sha256: 1bc19c17cb74061818ca42f318e51fab5728941a4fc74f5ae6227fbcca2f32ed
---

# [Mesh](Mesh.md).GetIndexCount

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public uint GetIndexCount(int submesh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| submesh | The index of the sub-mesh to get the indices for. See [subMeshCount](Mesh-subMeshCount.md). |

### Returns

**uint**
The index count.

### Description

Gets the index count of the given `sub-mesh`. If the mesh contains Mesh LODs, the index count of LOD0.

Additional resources: [SetIndices](Mesh.SetIndices.md), [GetIndexStart](Mesh.GetIndexStart.md).

---

## Declaration

```csharp
public uint GetIndexCount(int submesh,
int meshLod);
```

### Parameters

| Parameter | Description |
| --- | --- |
| submesh | The index of the sub-mesh to get the indices for. See [subMeshCount](Mesh-subMeshCount.md). |
| meshLod | The Mesh LOD index. A value of -1 gets the count for the sub-mesh. |

### Returns

**uint**
The index count.

### Description

Gets the index count of the given `sub-mesh` and level of detail. When meshlod has a value of -1, this returns the index count for the specified sub-mesh (which can include multiple LODs).
