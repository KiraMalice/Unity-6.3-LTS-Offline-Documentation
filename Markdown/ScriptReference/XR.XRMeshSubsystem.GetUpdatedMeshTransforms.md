---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRMeshSubsystem.GetUpdatedMeshTransforms.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRMeshSubsystem.GetUpdatedMeshTransforms.html"
source_sha256: db10eef88dd9a1b821c15757f5b0f6822f2b973711e0db1d0f2e3b47b9744bd9
---

# [XRMeshSubsystem](XR.XRMeshSubsystem.md).GetUpdatedMeshTransforms

## Declaration

```csharp
public NativeArray<MeshTransform> GetUpdatedMeshTransforms(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator to use for the returned NativeArray. |

### Returns

**NativeArray<MeshTransform>**
A new NativeArray of [MeshTransform](XR.MeshTransform.md)s.

### Description

Gets the updated mesh transforms.

Use this to get updated transforms for each mesh tracked by the subsystem. The number of transforms returned may be less than the total number of tracked meshes. The results may be affected by previous calls to this method. That is, only transforms that have changed since the last call to this method may be returned.  
  
 Typically, you should call this at regular intervals, for example, once per frame, in order to update the transform of each mesh. When a mesh is generated using [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md), the [MeshGenerationResult](XR.MeshGenerationResult.md)
also contains a transform and timestamp. Because generation is asynchronous, you can compare timestamps to ensure you are using the most recent transform. Larger values indicate newer transforms.  
  
 This method always returns a new NativeArray, even when there are no updated transforms. The caller is responsible for disposing the returned NativeArray.  
  
 Additional resources: [MeshTransform](XR.MeshTransform.md), [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md), [MeshGenerationResult](XR.MeshGenerationResult.md)
