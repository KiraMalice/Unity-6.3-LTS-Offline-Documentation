---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshUtility.AcquireReadOnlyMeshData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshUtility.AcquireReadOnlyMeshData.html"
source_sha256: d12e512dbeeacbe4a9c84ba9eb274e5983debcae6cf7f2e15bfa67e0203f2cd3
---

# [MeshUtility](MeshUtility.md).AcquireReadOnlyMeshData

## Declaration

```csharp
public static Mesh.MeshDataArray AcquireReadOnlyMeshData(Mesh mesh);
```

## Declaration

```csharp
public static Mesh.MeshDataArray AcquireReadOnlyMeshData(Mesh[] meshes);
```

## Declaration

```csharp
public static Mesh.MeshDataArray AcquireReadOnlyMeshData(List<Mesh> meshes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | The input mesh. |
| meshes | The input meshes. |

### Returns

**MeshDataArray**
Returns a read-only snapshot of Mesh data. See [MeshDataArray](Mesh.MeshDataArray.md) and [MeshData](Mesh.MeshData.md).

### Description

Gets a snapshot of Mesh data for read-only access in the Unity Editor.

This method retrieves the same data as [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).  
  
[Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) only retrieves data from meshes where [Mesh.isReadable](Mesh-isReadable.md) is `true`. In the Editor, all meshes are readable, even when [Mesh.isReadable](Mesh-isReadable.md) is set to `false`. This Editor-only method skips the `isReadable` check, and retrieves data whether [Mesh.isReadable](Mesh-isReadable.md) is `true` or `false`.  
  
Additional resources: [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md), [MeshDataArray](Mesh.MeshDataArray.md), [MeshData](Mesh.MeshData.md)
