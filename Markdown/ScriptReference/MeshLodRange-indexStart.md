---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshLodRange-indexStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshLodRange-indexStart.html"
source_sha256: d369d5f6fd4295f2fa46869159c77cdde7807c602bba7e36a7ee0fe52d7447e1
---

# [MeshLodRange](MeshLodRange.md).indexStart

## Declaration

```csharp
public uint indexStart;
```

### Description

This property, together with [indexCount](MeshLodRange-indexCount.md), determines which part of the whole index buffer is used by
a particular Mesh LOD.   
  
The index start is relative to the sub-mesh holding the LOD. This should be a positive number or zero.  
  
Additional resources: [indexCount](MeshLodRange-indexCount.md), [Mesh.SetLod](Mesh.SetLod.md), [Mesh.SetLods](Mesh.SetLods.md).
