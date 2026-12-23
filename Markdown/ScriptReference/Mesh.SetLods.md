---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetLods.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetLods.html"
source_sha256: 6aa35a9338a222404a4d63492f1276d409daa632d89f588c8ed2870fca7549ea
---

# [Mesh](Mesh.md).SetLods

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetLods(MeshLodRange[] levels,
int start,
int count,
int submesh,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetLods(MeshLodRange[] levels,
int submesh,
Rendering.MeshUpdateFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | Mesh update flags. If set to DontValidateIndices, then index range validation is skipped. |
| start | Starting index in the array. |
| count | Count of elements in array. |
| submesh | The sub-mesh index to set LODS for. |
| levelRanges | Index ranges for the mesh. |

### Description

Sets the Mesh LOD ranges (index start and index count) for a given sub-mesh with an array.

Note that each Mesh LOD range should be relative to the sub-mesh holding the LOD. See [MeshLodRange](MeshLodRange.md) for more information.

---

## Declaration

```csharp
public void SetLods(List<MeshLodRange> levels,
int submesh,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetLods(List<MeshLodRange> levels,
int start,
int count,
int submesh,
Rendering.MeshUpdateFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| submesh | Sub-mesh index to set LODs for. |
| levelRanges | Index ranges for the mesh. |
| flags | Mesh update flags. If set to DontValidateIndices, then index range validation is skipped. |
| start | Starting index in the array. |
| count | Count of elements in array. |

### Description

Sets the Mesh LOD ranges (index start and index count) for a given sub-mesh and Mesh LOD with a list.

Note that each Mesh LOD range should be relative to the sub-mesh holding the LOD. See [MeshLodRange](MeshLodRange.md) for more information.

---

## Declaration

```csharp
public void SetLods(NativeArray<MeshLodRange> levels,
int start,
int count,
int submesh,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetLods(NativeArray<MeshLodRange> levels,
int submesh,
Rendering.MeshUpdateFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| submesh | Sub-mesh index to set LODs for. |
| levelRanges | Index ranges for the mesh. |
| flags | Mesh update flags. If set to DontValidateIndices, then index range validation is skipped. |
| start | Starting index in the array. |
| count | Count of elements in array. |

### Description

Set a LOD ranges for a given submesh with a NativeArray.

Note that each Mesh LOD range should be relative to the sub-mesh holding the LOD. See [MeshLodRange](MeshLodRange.md) for more information.
