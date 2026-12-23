---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pose-operator_ne.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pose-operator_ne.html"
source_sha256: 9c30061d96b9b9bc3fb5739a3db1a29bde415b4e2a9e7f0e68001257927b6a87
---

# [Pose](Pose.md).operator !=

## Declaration

```csharp
public static bool operator !=(Pose a,
Pose b);
```

### Description

Returns true if two poses are not equal.

The Not Equals operator returns true if two Poses are not equivalent. Equivalent in this sense is determined by calling into the Equal operators of the internal Quaternion and Vector members of the pose. If either the Quaternion and Vector members are deemed not equal, then the two poses are not equivalent.
