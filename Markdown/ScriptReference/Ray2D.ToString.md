---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Ray2D.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Ray2D.ToString.html"
source_sha256: 6aaeefddb453eb001a822b39fe742ccf0d0ae544c58235c4aab55d1a5cdb25bb
---

# [Ray2D](Ray2D.md).ToString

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

Returns a formatted string for this 2D ray.

Defaults to two digits displayed (format="F2"). For more information, see Microsoft's documentation on [Standard numeric format strings](https://docs.microsoft.com/en-us/dotnet/standard/base-types/standard-numeric-format-strings#FFormatString).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Ray2D ray = new Ray2D(Vector2.zero, Vector2.zero);
        Debug.Log(ray.ToString()); // output displayed as: "Origin: (0.00, 0.00), Dir: (0.00, 0.00)"
    }
}
```
