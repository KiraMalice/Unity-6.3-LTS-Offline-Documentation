---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-operator_eq.html"
source_sha256: 782ab4223192468bdc4de9200687809028bbf550edfef2816efb04337b4e0ca2
---

# [Vector2](Vector2.md).operator ==

## Declaration

```csharp
public static bool operator ==(Vector2 lhs,
Vector2 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to compare. |
| rhs | The second vector to compare. |

### Description

Returns true if two vectors are approximately equal.

To allow for floating point inaccuracies, the two vectors are considered equal if the magnitude of their difference is less than 1e-5.  
  
Additional resources: [Equals](Vector2.Equals.md)
