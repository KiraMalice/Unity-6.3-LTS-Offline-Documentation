---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-operator_eq.html"
source_sha256: 632eea3b9298874e1e53aa950f2aff1f73708abe5ffc423aade9cdc97375db64
---

# [Vector4](Vector4.md).operator ==

## Declaration

```csharp
public static bool operator ==(Vector4 lhs,
Vector4 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to compare. |
| rhs | The second vector to compare. |

### Description

Returns true if two vectors are approximately equal.

To allow for floating point inaccuracies, the two vectors are considered equal if the magnitude of their difference is less than 1e-5.  
  
Additional resources: [Equals](Vector4.Equals.md)
