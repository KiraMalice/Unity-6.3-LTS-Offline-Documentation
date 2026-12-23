---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion-operator_eq.html"
source_sha256: 3632f7f365e26fec587f0a75bb287a9e6b38da8ab0bbd69d9ee77ce3e7bc0784
---

# [Quaternion](Quaternion.md).operator ==

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static bool operator ==(Quaternion lhs,
Quaternion rhs);
```

### Description

Are two quaternions equal to each other?

This function tests whether dot product of two quaternions is close to 1.0.  
  
Note that because quaternions can represent rotations that are up to two full revolutions
(720 degrees), this comparison can return `false` even if resulting rotations look the same.
