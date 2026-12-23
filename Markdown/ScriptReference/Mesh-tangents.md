---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-tangents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-tangents.html"
source_sha256: c49bb488153505d848b9acc0cf86279c365afd0e043af3dcb4899d14e13b5703
---

# [Mesh](Mesh.md).tangents

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Vector4[] tangents;
```

### Description

The tangents of the Mesh.

Tangents are mostly used in bump-mapped Shaders. A tangent is a unit-length vector that follows Mesh
surface along horizontal (U) texture direction. Tangents in Unity are represented as [Vector4](Vector4.md),
with *x,y,z* components defining the vector, and `w` used to flip the binormal if needed.  
  
Unity calculates the other surface vector (binormal) by taking a cross product between the normal
and the tangent, and multiplying the result by tangent.w. Therefore, `w` should always be 1 or -1.  
  
You should calculate tangents yourself if you plan to use bump-mapped shaders on the Mesh.
Assign tangents after assigning [normals](Mesh-normals.md) or using [RecalculateNormals](Mesh.RecalculateNormals.md).  
  
**Note:** To make changes to the [tangents](Mesh-tangents.md), it is important to
copy the tangents from the [Mesh](Mesh.md). Once the [tangents](Mesh-tangents.md) have been copied and
changed, the [tangents](Mesh-tangents.md) can be reassigned back to the [Mesh](Mesh.md).
