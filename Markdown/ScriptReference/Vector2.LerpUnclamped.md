---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.LerpUnclamped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.LerpUnclamped.html"
source_sha256: e4d9c4b0da3e000855217f36bda8b5c215e06320ff6911c3c3d57cbf146b4f67
---

# [Vector2](Vector2.md).LerpUnclamped

## Declaration

```csharp
public static Vector2 LerpUnclamped(Vector2 a,
Vector2 b,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first vector to interpolate between. |
| b | The second vector to interpolate between. |
| t | The amount to interpolate between. |

### Returns

**Vector2**
When `t` is equal to 0, returns `a`. When `t` is equal to 1, returns `b`. When `t` is equal to 0.5, returns the midpoint of `a` and `b`.

### Description

Linearly interpolates between vectors `a` and `b` by `t`.

When `t` = 0 returns `a`.   
When `t` = 1 return `b`.   
When `t` = 0.5 returns the midpoint of `a` and `b`.  
  
Additional resources: [Lerp](Vector2.Lerp.md).
