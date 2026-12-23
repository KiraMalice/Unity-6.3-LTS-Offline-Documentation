---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Reflect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Reflect.html"
source_sha256: f4ce3d83bee042c3a951938173da2bee7eb292bfb8c73de2a05e2af74e5573bd
---

# [Vector2](Vector2.md).Reflect

## Declaration

```csharp
public static Vector2 Reflect(Vector2 inDirection,
Vector2 inNormal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inDirection | The direction vector towards the surface. |
| inNormal | The normal vector that defines the surface. |

### Returns

**Vector2**
A vector of equal magnitude to `inDirection` but with its direction reflected.

### Description

Reflects a vector off the surface defined by a normal.

This method calculates a reflected vector using the following formula: v = inDirection - 2 \* inNormal \* dot(inDirection inNormal). The `inNormal` vector defines a surface. A surface's normal is the vector that is perpendicular to
its surface. The `inDirection` vector is treated as a directional arrow coming into the surface.
