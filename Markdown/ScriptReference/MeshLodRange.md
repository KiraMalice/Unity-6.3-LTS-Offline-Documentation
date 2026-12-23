---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshLodRange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshLodRange.html"
source_sha256: e843e232ea8fe38f5e9eaf7048320dc79f65c2278c38e62d76f083b4b42dcb32
---

# MeshLodRange

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Index range (start index and index count) describing a single Mesh LOD within a [Mesh](Mesh.md).  
  
The index range is relative to the sub-mesh holding the LOD. Add [SubMeshDescriptor.indexStart](Rendering.SubMeshDescriptor-indexStart.md) to this range to calculate the absolute position of the LOD within the whole index buffer.  
  
Additional resources: [Mesh.SetLod](Mesh.SetLod.md), [Mesh.SetLods](Mesh.SetLods.md).

### Properties

| Property | Description |
| --- | --- |
| [indexCount](MeshLodRange-indexCount.md) | This property, together with indexStart, determines which part of the whole index buffer is used by a particular Mesh LOD. This should be a positive number or zero.Additional resources: indexStart, Mesh.SetLod, Mesh.SetLods. |
| [indexStart](MeshLodRange-indexStart.md) | This property, together with indexCount, determines which part of the whole index buffer is used by a particular Mesh LOD. The index start is relative to the sub-mesh holding the LOD. This should be a positive number or zero.Additional resources: indexCount, Mesh.SetLod, Mesh.SetLods. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MeshLodRange](MeshLodRange-ctor.md) | Create a MeshLodRange. |
