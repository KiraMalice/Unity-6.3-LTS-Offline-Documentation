---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRMeshSubsystem.TryGetMeshInfos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRMeshSubsystem.TryGetMeshInfos.html"
source_sha256: 0ebcca7094419d5e23bd56bff96150bc6a7303ddad96b36904d3e5d02bd20524
---

# [XRMeshSubsystem](XR.XRMeshSubsystem.md).TryGetMeshInfos

## Declaration

```csharp
public bool TryGetMeshInfos(List<MeshInfo> meshInfosOut);
```

### Parameters

| Parameter | Description |
| --- | --- |
| meshInfosOut | A `List` of [MeshInfo](XR.MeshInfo.md)s to be filled. Passing `null` will throw an `ArgumentNullException`. |

### Returns

**bool**
`True` if the `List` was populated.

### Description

Gets information about every Mesh the system currently tracks.

Use this to determine which meshes have been added, changed, or removed.  
  
 **Note:** This method provides state changes since the last time the method was called. Typically, a single system should manage this information.  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md)
