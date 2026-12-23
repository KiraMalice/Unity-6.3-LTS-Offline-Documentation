---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-constraints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-constraints.html"
source_sha256: 81a075fbc0dad7fc6b8eb39321448a8077fc618c11b11425af25992b76db4dd7
---

# [Rigidbody2D](Rigidbody2D.md).constraints

## Declaration

```csharp
public RigidbodyConstraints2D constraints;
```

### Description

Controls which degrees of freedom are allowed for the simulation of this [Rigidbody2D](Rigidbody2D.md).

By default this is set to [RigidbodyConstraints2D.None](RigidbodyConstraints2D.None.md), allowing rotation and movement along all axes.  
  
In some cases, you may want to constrain a [Rigidbody2D](Rigidbody2D.md) to only move or rotate along some axes. You can use the bitwise OR operator to combine multiple constraints.  
  
Additional resources: [RigidbodyConstraints2D](RigidbodyConstraints2D.md).
