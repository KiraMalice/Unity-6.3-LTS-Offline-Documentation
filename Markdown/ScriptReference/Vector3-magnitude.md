---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-magnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-magnitude.html"
source_sha256: f05a5f3afc30f7c549d34ef1e8fe75398d5a2b51ccefae643fce0be2d8f8dd85
---

# [Vector3](Vector3.md).magnitude

## Declaration

```csharp
public float magnitude;
```

### Description

Returns the length of this vector (Read Only).

The length of the vector is square root of `(x*x+y*y+z*z)`.  
  
If you only need to compare magnitudes of some vectors, you can compare squared magnitudes of them
using [sqrMagnitude](Vector3-sqrMagnitude.md) (computing squared magnitudes is faster).  
  
Additional resources: [sqrMagnitude](Vector3-sqrMagnitude.md).
