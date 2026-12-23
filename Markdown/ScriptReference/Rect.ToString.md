---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect.ToString.html"
source_sha256: c61417ddfaaae5178981740d73b809df6cad35c8887d19def13492deca023d89
---

# [Rect](Rect.md).ToString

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

Returns a formatted string for this `Rect`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Rect rect = new Rect(0, 0, 10, 10);
        print(rect);
    }
}
```
