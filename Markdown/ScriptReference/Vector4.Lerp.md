---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.Lerp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.Lerp.html"
source_sha256: 0007cdcdcfc692afcdab7f6a9c73b6a22e370d78c81de1309ffc147dfdb33876
---

# [Vector4](Vector4.md).Lerp

## Declaration

```csharp
public static Vector4 Lerp(Vector4 a,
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
  
The parameter `t` is clamped between [0...1].  
  
When `t` = 0 returns `a`.   
When `t` = 1 returns `b`.   
When `t` = 0.5 returns the midpoint of `a` and `b`.  
  
Additional resources: [LerpUnclamped](Vector4.LerpUnclamped.md).
