---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationResult.MeshCollider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationResult.MeshCollider.html"
source_sha256: 37556de5607f605dff4fdde7c53070ac77921384f7e15abf9120ecee887d7070
---

# [MeshGenerationResult](XR.MeshGenerationResult.md).MeshCollider

## Declaration

```csharp
public MeshCollider MeshCollider;
```

### Description

If the generation was successful, physics data has been written to this [MeshCollider](MeshCollider.md).

Check [MeshGenerationResult.Status](XR.MeshGenerationResult.Status.md) to determine if the generation was successful. [MeshCollider](MeshCollider.md) may be null if a null [MeshCollider](MeshCollider.md) was provided to [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md).  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md)
