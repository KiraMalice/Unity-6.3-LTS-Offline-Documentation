---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-sqrMagnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-sqrMagnitude.html"
source_sha256: e19e4011b0c25732664ca851a5068c062c0c941a0ca9b14d3fc7a880f7d68401
---

# [Vector2](Vector2.md).sqrMagnitude

## Declaration

```csharp
public float sqrMagnitude;
```

### Description

Returns the squared length of this vector (Read Only).

Calculating the squared magnitude instead of the [magnitude](Vector2-magnitude.md) is much faster.
Often if you are comparing magnitudes of two vectors you can just compare
their squared magnitudes.  
  
Additional resources: [magnitude](Vector2-magnitude.md).
