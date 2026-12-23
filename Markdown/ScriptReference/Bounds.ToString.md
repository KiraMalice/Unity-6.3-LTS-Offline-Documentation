---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Bounds.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Bounds.ToString.html"
source_sha256: bd3e85e8823cf2cf1b205b3488b95710fe1c2ffd6d6232d4df38ebb619a22436
---

# [Bounds](Bounds.md).ToString

## Declaration

```csharp
public string ToString();
```

## Declaration

```csharp
public string ToString(string format);
```

## Declaration

```csharp
public string ToString(string format,
IFormatProvider formatProvider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | A numeric format string. |
| formatProvider | An object that specifies culture-specific formatting. |

### Description

Returns a formatted string for the bounds.

Defaults to two digits displayed (format="F2"). For more information, see Microsoft's documentation on [Standard numeric format strings](https://docs.microsoft.com/en-us/dotnet/standard/base-types/standard-numeric-format-strings#FFormatString).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Bounds bounds = new Bounds(Vector3.zero, Vector3.zero);
        Debug.Log(bounds.ToString()); // output displayed as: "Center: (0.00, 0.00, 0.00), Extents: (0.00, 0.00, 0.00)"
    }
}
```
