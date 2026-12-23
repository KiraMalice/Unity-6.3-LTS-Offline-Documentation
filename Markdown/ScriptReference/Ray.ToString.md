---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Ray.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Ray.ToString.html"
source_sha256: d5b87e324041e24478ef6e634fc3f3a122f3cb23962390f57a3b0a3cc6bbf0fb
---

# [Ray](Ray.md).ToString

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

Returns a formatted string for this ray.

Defaults to two digits displayed (format="F2"). For more information, see Microsoft's documentation on [Standard numeric format strings](https://docs.microsoft.com/en-us/dotnet/standard/base-types/standard-numeric-format-strings#FFormatString).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Ray ray = new Ray(Vector3.zero, Vector3.zero);
        Debug.Log(ray.ToString()); // output displayed as: "Origin: (0.00, 0.00, 0.00), Dir: (0.00, 0.00, 0.00)"
    }
}
```
