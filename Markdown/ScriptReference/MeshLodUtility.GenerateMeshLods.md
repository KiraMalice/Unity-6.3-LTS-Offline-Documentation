---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshLodUtility.GenerateMeshLods.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshLodUtility.GenerateMeshLods.html"
source_sha256: 88cb262ac5029118ad15e728cf934c25388b93e7a987a2d680caad698abc5bb5
---

# [MeshLodUtility](MeshLodUtility.md).GenerateMeshLods

## Declaration

```csharp
public static void GenerateMeshLods(Mesh mesh,
int meshLodLimit);
```

## Declaration

```csharp
public static void GenerateMeshLods(Mesh mesh,
MeshLodUtility.LodGenerationFlags flags,
int meshLodLimit);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | Mesh to generate LODs for. |
| meshLodLimit | The maximum number of LOD levels to generate. If the value is 0, the method does not generate any extra LOD levels in addition to the original mesh. If the value is negative, the generation process stops when the next Mesh LOD level has around 64 indices. |
| flags | Mesh Generation settings. |

### Description

Creates automatic Mesh LOD for a given mesh.
