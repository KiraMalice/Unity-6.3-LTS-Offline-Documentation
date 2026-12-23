---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetLods.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetLods.html"
source_sha256: 67791d881c95a4527c821352bd44515506fcb57582507cfa7dd761c9b90e75e2
---

# [Mesh](Mesh.md).GetLods

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public MeshLodRange[] GetLods(int submesh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| subMeshIndex | Sub-mesh index to get LOD ranges from. |

### Returns

**MeshLodRange[]**
Index ranges for all LODs in this sub-mesh.

### Description

Gets an array containing the Mesh LOD ranges (index start and index count) for a given Mesh LOD.

Note that the Mesh LOD range is relative to the sub-mesh holding the LOD. See [MeshLodRange](MeshLodRange.md) for more information.

---

## Declaration

```csharp
public void GetLods(List<MeshLodRange> levels,
int submesh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| levelRanges | List to store LOD ranges for all LODs in this sub-mesh. |
| submesh | Sub-mesh to get LODs from. |

### Description

Gets all index ranges for a given sub-mesh.

Note that the Mesh LOD range is relative to the sub-mesh holding the LOD. See [MeshLodRange](MeshLodRange.md) for more information.
