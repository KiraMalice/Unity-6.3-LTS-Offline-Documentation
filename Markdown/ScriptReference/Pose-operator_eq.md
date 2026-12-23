---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pose-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pose-operator_eq.html"
source_sha256: 265b0f940406257a5c9d8d1ac5acab815ba49adaa34ded47b022ff1f2b865717
---

# [Pose](Pose.md).operator ==

## Declaration

```csharp
public static bool operator ==(Pose a,
Pose b);
```

### Description

Returns true if two poses are equal.

The equals operator returns true if two Poses are equivalent. Equivalent in this sense is determined by calling into the Equal operators of the internal Quaternion and Vector members of the pose. If both Quaternion and Vector members are deemed equal, then the two poses are equivalent.
