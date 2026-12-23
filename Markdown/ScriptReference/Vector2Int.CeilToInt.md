---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2Int.CeilToInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2Int.CeilToInt.html"
source_sha256: a7a36103e94671d9b8f0ef05cdb35be3971a02e793ae4c90df8a439766756eca
---

# [Vector2Int](Vector2Int.md).CeilToInt

## Declaration

```csharp
public static Vector2Int CeilToInt(Vector2 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector2 to convert. |

### Returns

**Vector2Int**
The converted Vector2 as a Vector2Int.

### Description

Converts a [Vector2](Vector2.md) to a [Vector2Int](Vector2Int.md) by doing a Ceiling to each value.

As there is a conversion of float to integer, there is a loss of precision.
