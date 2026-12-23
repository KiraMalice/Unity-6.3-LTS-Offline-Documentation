---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationStatus.Canceled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationStatus.Canceled.html"
source_sha256: 13126fcce0711dd25147cbeb88f21abf8cc214e1e1e0145fee37b16003676cb7
---

# [MeshGenerationStatus](XR.MeshGenerationStatus.md).Canceled

## Declaration

```csharp

```

### Description

The mesh generation was canceled.

This can happen if the [XRMeshSubsystem](XR.XRMeshSubsystem.md) is stopped or destroyed while meshes are being generated.
No data is written to the [Mesh](Mesh.md) or [[MeshCollider] provided during the call to [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md).  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md), [MeshGenerationResult](XR.MeshGenerationResult.md)
