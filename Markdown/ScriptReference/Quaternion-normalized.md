---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion-normalized.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion-normalized.html"
source_sha256: d2cf29b59c3d30efc99ffff16ffbeaf727e3a4a614729ad857debd25a207228b
---

# [Quaternion](Quaternion.md).normalized

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public Quaternion normalized;
```

### Description

Returns this quaternion with a magnitude of 1 (Read Only).

When normalized, a quaternion keeps the same orientation but its magnitude is 1.0.  
  
Note that the current quaternion is unchanged and a new normalized quaternion is returned. If you
want to normalize the original quaternion, use the [Normalize](Quaternion.Normalize.md) method instead.  
  
If the quaternion is too small to be normalized [Quaternion.identity](Quaternion-identity.md) will be returned.  
  
Additional resources: [Normalize](Quaternion.Normalize.md) function.
