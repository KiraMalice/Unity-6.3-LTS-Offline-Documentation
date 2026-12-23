---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationResult.Scale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationResult.Scale.html"
source_sha256: 42add475e32cb1f1943f3337f560bc7e2605a0605b3f6b12000fb32798e127c2
---

# [MeshGenerationResult](XR.MeshGenerationResult.md).Scale

## Declaration

```csharp
public Vector3 Scale;
```

### Description

The scale associated with the generated mesh relative to the session origin.

This value will be [Vector3.one](Vector3-one.md) unless the [MeshGenerationOptions.ConsumeTransform](XR.MeshGenerationOptions.ConsumeTransform.md) flag was provided to [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md).  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md)
