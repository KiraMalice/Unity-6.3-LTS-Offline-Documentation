---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics.GeometryHolder.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics.GeometryHolder.Create.html"
source_sha256: 825b20f0b1d0c0e2281516e6f5c2cfba8d5a3df3ffc91b4bd765cc75eb86bc30
---

# [GeometryHolder](LowLevelPhysics.GeometryHolder.md).Create

## Declaration

```csharp
public static LowLevelPhysics.GeometryHolder Create(T geometry);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to store in this GeometryHolder. |

### Returns

**GeometryHolder**
Returns the GeometryHolder object with the geometric shape stored inside.

### Description

Create a GeometryHolder object with a specified geometric shape.

Additional resources: [BoxGeometry](LowLevelPhysics.BoxGeometry.md), [SphereGeometry](LowLevelPhysics.SphereGeometry.md), [CapsuleGeometry](LowLevelPhysics.CapsuleGeometry.md), [ConvexMeshGeometry](LowLevelPhysics.ConvexMeshGeometry.md), [TriangleMeshGeometry](LowLevelPhysics.TriangleMeshGeometry.md), [TerrainGeometry](LowLevelPhysics.TerrainGeometry.md).
