---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-magnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-magnitude.html"
source_sha256: 4dccc6f5928ca5e8af0d7253be3d53bd22411bfc0c5d8bd5498011388808b98f
---

# [Vector2](Vector2.md).magnitude

## Declaration

```csharp
public float magnitude;
```

### Description

Returns the length of this vector (Read Only).

The length of the vector is square root of `(x*x+y*y)`.  
  
If you only need to compare magnitudes of some vectors, you can compare squared magnitudes of them
using [sqrMagnitude](Vector2-sqrMagnitude.md) (computing squared magnitudes is faster).  
  
Additional resources: [sqrMagnitude](Vector2-sqrMagnitude.md).
