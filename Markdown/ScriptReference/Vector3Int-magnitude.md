---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3Int-magnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3Int-magnitude.html"
source_sha256: b767d7e63918481eaa924f243098775a960ca99ca53bd482fd1c08dac5fb3088
---

# [Vector3Int](Vector3Int.md).magnitude

## Declaration

```csharp
public float magnitude;
```

### Description

Returns the length of this vector (Read Only).

The length of the vector is square root of `(x*x+y*y+z*z)`.  
  
If you only need to compare magnitudes of some vectors, you can compare squared magnitudes of them
using [sqrMagnitude](Vector3Int-sqrMagnitude.md) (computing squared magnitudes is faster).  
  
Additional resources: [sqrMagnitude](Vector3Int-sqrMagnitude.md).
