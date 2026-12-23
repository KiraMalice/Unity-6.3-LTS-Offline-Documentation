---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRMeshSubsystem.SetBoundingVolume.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRMeshSubsystem.SetBoundingVolume.html"
source_sha256: f569ac238d2af056d3d7452dca3c5b59562e9884d3125d6c64d78cbd08cceee1
---

# [XRMeshSubsystem](XR.XRMeshSubsystem.md).SetBoundingVolume

## Declaration

```csharp
public bool SetBoundingVolume(Vector3 origin,
Vector3 extents);
```

### Description

Set the bounding volume to restrict the space in which Unity generates and tracks Meshes.  
  
The bounding volume is an Axis Aligned Bounding Box (AABB) centered at the `origin` and extends in each dimension as defined in `extents`.  
  
The units of measurement depend on the provider.
