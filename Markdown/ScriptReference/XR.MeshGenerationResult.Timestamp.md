---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationResult.Timestamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationResult.Timestamp.html"
source_sha256: eda70ef68fa02e4b75e017788cdc166b884e19b6b3a41d4fedc4c4f9e72e412b
---

# [MeshGenerationResult](XR.MeshGenerationResult.md).Timestamp

## Declaration

```csharp
public ulong Timestamp;
```

### Description

The timestamp associated with the generated mesh.

Because generation is asynchronous, the transform provided by this [MeshGenerationResult](XR.MeshGenerationResult.md) may be older than the most recent transform provided by
[XRMeshSubsystem.GetUpdatedMeshTransforms](XR.XRMeshSubsystem.GetUpdatedMeshTransforms.md). Compare timestamps to ensure you are using the most recent transform.  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md), [XRMeshSubsystem.GetUpdatedMeshTransforms](XR.XRMeshSubsystem.GetUpdatedMeshTransforms.md)
