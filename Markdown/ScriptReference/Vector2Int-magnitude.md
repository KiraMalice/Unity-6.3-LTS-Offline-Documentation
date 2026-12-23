---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2Int-magnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2Int-magnitude.html"
source_sha256: 711625d7d41c4a1f7f588299342f7e7092df63e32e996619dbc463e9fc9bcd9d
---

# [Vector2Int](Vector2Int.md).magnitude

## Declaration

```csharp
public float magnitude;
```

### Description

Returns the length of this vector (Read Only).

The length of the vector is square root of `(x*x+y*y)`.  
  
If you only need to compare magnitudes of some vectors, you can compare squared magnitudes of them
using [sqrMagnitude](Vector2Int-sqrMagnitude.md) (computing squared magnitudes is faster).  
  
Additional resources: [sqrMagnitude](Vector2Int-sqrMagnitude.md).
