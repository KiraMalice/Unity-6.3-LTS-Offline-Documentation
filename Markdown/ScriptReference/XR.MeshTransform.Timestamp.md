---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshTransform.Timestamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshTransform.Timestamp.html"
source_sha256: 99a22db9ed60be46b9ef936b613cc91492f3be9d517eb6f93ac7b6d494fc4324
---

# [MeshTransform](XR.MeshTransform.md).Timestamp

## Declaration

```csharp
public ulong Timestamp;
```

### Description

The timestamp associated with this transform.

A larger value indicates a more recent time. This timestamp can be compared with [MeshGenerationResult.Timestamp](XR.MeshGenerationResult.Timestamp.md) to determine whether the generation result (which is asynchronous) contains a newer transform.  
  
 Additional resources: [XRMeshSubsystem.GetUpdatedMeshTransforms](XR.XRMeshSubsystem.GetUpdatedMeshTransforms.md)
