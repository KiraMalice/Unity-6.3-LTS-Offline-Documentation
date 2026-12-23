---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSource-size.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSource-size.html"
source_sha256: 6d1792d86931143c12b5049c5391b4eb261a27f0653d8ca1decf48d61b22e33b
---

# [NavMeshBuildSource](AI.NavMeshBuildSource.md).size

## Declaration

```csharp
public Vector3 size;
```

### Description

Describes the dimensions of the shape.

Used only for the primitive shapes: Sphere, Capsule, Box.  
  
• Sphere: size is the dimensions of a box enclosing the sphere (i.e., x, y, and z are all equal to the diameter).  
  
• Box: size is the dimensions of the box.  
  
• Capsule: size is the dimensions of a box enclosing the capsule (i.e., x and z are equal to the diameter of the capsule and y is the height).
