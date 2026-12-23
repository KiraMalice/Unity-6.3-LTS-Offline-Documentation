---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.LerpUnclamped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.LerpUnclamped.html"
source_sha256: ddbce6e2679774b6001286ac0ee2895aa679e7b9a733a64cd3a002f449f9961d
---

# [Vector4](Vector4.md).LerpUnclamped

## Declaration

```csharp
public static Vector4 LerpUnclamped(Vector4 a,
Vector4 b,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first point to interpolate between. |
| b | The second point to interpolate between. |
| t | The amount to interpolate between. |

### Returns

**Vector4**
When `t` is equal to 0, returns `a`. When `t` is equal to 1, returns `b`. When `t` is equal to 0.5, returns the midpoint of `a` and `b`.

### Description

Linearly interpolates between two vectors.

Interpolates between `a` and `b` by amount `t`.  
  
When `t` = 0 returns `a`.   
When `t` = 1 returns `b`.   
When `t` = 0.5 returns the midpoint of `a` and `b`.  
  
Additional resources: [Lerp](Vector4.Lerp.md).
