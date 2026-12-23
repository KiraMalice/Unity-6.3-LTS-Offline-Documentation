---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3Int.FloorToInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3Int.FloorToInt.html"
source_sha256: 066f78503f74db799d397e100b3676105d0c858200adaacd3b5ed0ebde393842
---

# [Vector3Int](Vector3Int.md).FloorToInt

## Declaration

```csharp
public static Vector3Int FloorToInt(Vector3 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector3 to convert. |

### Returns

**Vector3Int**
The converted Vector3 as a Vector3Int.

### Description

Converts a given [Vector3](Vector3.md) into a `Vector3Int` by doing a Floor to each value.

As there is a conversion of float to integer, there is a loss of precision.
