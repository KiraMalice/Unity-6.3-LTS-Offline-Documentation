---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color32.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color32.ToString.html"
source_sha256: 348998a5a5389f23e29182e45ae4d18a6a69e82eb56879ce7ae56d21d1a85277
---

# [Color32](Color32.md).ToString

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

Returns a formatted string for this color.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color32 color = Color.white;
        print(color.ToString("x"));
    }
}
```
