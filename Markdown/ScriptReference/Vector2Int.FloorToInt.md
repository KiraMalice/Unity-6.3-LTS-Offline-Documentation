---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2Int.FloorToInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2Int.FloorToInt.html"
source_sha256: adc109c6eddb4af54274dec08d0559d37fdd38ae35f93c9d5f0577ad9f09dcb5
---

# [Vector2Int](Vector2Int.md).FloorToInt

## Declaration

```csharp
public static Vector2Int FloorToInt(Vector2 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector2 to convert. |

### Returns

**Vector2Int**
The converted Vector2 as a Vector2Int.

### Description

Converts a [Vector2](Vector2.md) to a [Vector2Int](Vector2Int.md) by doing a Floor to each value.

As there is a conversion of float to integer, there is a loss of precision.
