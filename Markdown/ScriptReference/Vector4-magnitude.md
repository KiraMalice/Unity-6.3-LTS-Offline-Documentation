---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-magnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-magnitude.html"
source_sha256: b1c0e6bc31d253e33329c61b93e304832f4bdcc22a8a9f4be38a82f6ccf823c8
---

# [Vector4](Vector4.md).magnitude

## Declaration

```csharp
public float magnitude;
```

### Description

Returns the length of this vector (Read Only).

The length of the vector is square root of `(x*x+y*y+z*z+w*w)`.  
  
If you only need to compare magnitudes of some vectors, you can compare squared magnitudes of them
using [sqrMagnitude](Vector4-sqrMagnitude.md) (computing squared magnitudes is faster).  
  
Additional resources: [sqrMagnitude](Vector4-sqrMagnitude.md).
