---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3Int-sqrMagnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3Int-sqrMagnitude.html"
source_sha256: feb1e35000690bab7646fb0a379b67f77d502f1afc9d0d23195fa969f35ed571
---

# [Vector3Int](Vector3Int.md).sqrMagnitude

## Declaration

```csharp
public int sqrMagnitude;
```

### Description

Returns the squared length of this vector (Read Only).

Calculating the squared magnitude instead of the [magnitude](Vector3Int-magnitude.md) is much faster.  
  
Often if you are comparing magnitudes of two vectors you can just compare their squared magnitudes.  
  
Additional resources: [magnitude](Vector3Int-magnitude.md).
