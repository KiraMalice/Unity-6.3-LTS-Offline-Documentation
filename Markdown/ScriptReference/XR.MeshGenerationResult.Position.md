---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationResult.Position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationResult.Position.html"
source_sha256: f18a4c9e65bd8390c671832566b85f85e66eb37ae5cc2ee69b781ece3b6e21c3
---

# [MeshGenerationResult](XR.MeshGenerationResult.md).Position

## Declaration

```csharp
public Vector3 Position;
```

### Description

The position associated with the generated mesh relative to the session origin.

This value will be zero unless the [MeshGenerationOptions.ConsumeTransform](XR.MeshGenerationOptions.ConsumeTransform.md) flag was provided to [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md).  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md)
