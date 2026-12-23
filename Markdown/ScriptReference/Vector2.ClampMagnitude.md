---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.ClampMagnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.ClampMagnitude.html"
source_sha256: d492e68bb289a711bc9850ec939f722181ef61552b6472977d2913a5cfc8f67c
---

# [Vector2](Vector2.md).ClampMagnitude

## Declaration

```csharp
public static Vector2 ClampMagnitude(Vector2 vector,
float maxLength);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vector | The vector to clamp. |
| maxLength | The maximum length to clamp the vector to. |

### Returns

**Vector2**
A copy of `vector` with its magnitude clamped to `maxLength`.

### Description

Creates a copy of a given vector, with its magnitude clamped to a maximum length.
