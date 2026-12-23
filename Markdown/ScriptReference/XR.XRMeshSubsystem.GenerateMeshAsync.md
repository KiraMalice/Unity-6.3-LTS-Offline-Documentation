---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRMeshSubsystem.GenerateMeshAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRMeshSubsystem.GenerateMeshAsync.html"
source_sha256: a4a003519f4b827cd4ee1dba598f53ebbac0c6c9b20076312b789009acc90f78
---

# [XRMeshSubsystem](XR.XRMeshSubsystem.md).GenerateMeshAsync

## Declaration

```csharp
public void GenerateMeshAsync(XR.MeshId meshId,
Mesh mesh,
MeshCollider meshCollider,
XR.MeshVertexAttributes attributes,
Action<MeshGenerationResult> onMeshGenerationComplete);
```

### Parameters

| Parameter | Description |
| --- | --- |
| meshId | The [MeshId](XR.MeshId.md) of the mesh you wish to generate. |
| mesh | The [Mesh](Mesh.md) to write the results into. |
| meshCollider | (Optional) The [MeshCollider](MeshCollider.md) to populate with physics data. This may be null. |
| attributes | The vertex attributes you'd like to use. |
| onMeshGenerationComplete | The delegate to invoke when the generation completes. |

### Description

Requests the generation of the Mesh with [MeshId](XR.MeshId.md) `meshId`. Unity calls `onMeshGenerationComplete` when generation finishes.

Use this method to request that a mesh is asynchronously generated. "Generation" includes extracting the mesh data from the subsystem's mesh provider (e.g., an AR device) and baking the [MeshCollider](MeshCollider.md) (if `meshCollider` is not null).  
  
 This happens in a background thread. For large meshes, this can take several frames to complete. `onMeshGenerationComplete` is invoked when the generation completes.  
  
 The mesh vertices are provided in session space.  
  
 Additional resources: [XRMeshSubsystem.TryGetMeshInfos](XR.XRMeshSubsystem.TryGetMeshInfos.md)

---

## Declaration

```csharp
public void GenerateMeshAsync(XR.MeshId meshId,
Mesh mesh,
MeshCollider meshCollider,
XR.MeshVertexAttributes attributes,
Action<MeshGenerationResult> onMeshGenerationComplete,
XR.MeshGenerationOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| meshId | The [MeshId](XR.MeshId.md) of the mesh you wish to generate. |
| mesh | The [Mesh](Mesh.md) to write the results into. |
| meshCollider | (Optional) The [MeshCollider](MeshCollider.md) to populate with physics data. This may be null. |
| attributes | The vertex attributes you'd like to use. |
| onMeshGenerationComplete | The delegate to invoke when the generation completes. |
| options | The mesh generation options. |

### Description

Requests the generation of the Mesh with [MeshId](XR.MeshId.md) `meshId`. Unity calls `onMeshGenerationComplete` when generation finishes.

This variant allows you to specify additional mesh generation options.  
  
 **Note:** If the [MeshGenerationOptions.ConsumeTransform](XR.MeshGenerationOptions.ConsumeTransform.md) flag is set in the `options` argument, the resulting mesh will be relative to the transform provided by the [MeshGenerationResult](XR.MeshGenerationResult.md). If this flag is not set, the vertices are transformed into session space and the [MeshGenerationResult](XR.MeshGenerationResult.md) will contain an identity transform.  
  
 Additional resources: [XRMeshSubsystem.TryGetMeshInfos](XR.XRMeshSubsystem.TryGetMeshInfos.md)
