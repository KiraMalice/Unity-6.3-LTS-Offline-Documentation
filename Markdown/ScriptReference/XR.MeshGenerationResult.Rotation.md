---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationResult.Rotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationResult.Rotation.html"
source_sha256: 36453e444399809fe7a843bcf4298f21e4297e122d3650946cef8137346f9eee
---

# [MeshGenerationResult](XR.MeshGenerationResult.md).Rotation

## Declaration

```csharp
public Quaternion Rotation;
```

### Description

The rotation associated with the generated mesh relative to the session origin.

This value will be [Quaternion.identity](Quaternion-identity.md) unless the [MeshGenerationOptions.ConsumeTransform](XR.MeshGenerationOptions.ConsumeTransform.md) flag was provided to [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md).  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md)
