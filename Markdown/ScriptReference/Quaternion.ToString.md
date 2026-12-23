---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.ToString.html"
source_sha256: eef22e95d759a4304c71422e1bd9074f4042c76a6146f5aa97444ab311f18410
---

# [Quaternion](Quaternion.md).ToString

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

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

Returns a formatted string for this quaternion.

Defaults to five digits displayed (format="F5"). For more information, see Microsoft's documentation on [Standard numeric format strings](https://docs.microsoft.com/en-us/dotnet/standard/base-types/standard-numeric-format-strings#FFormatString).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Quaternion quaternion = new Quaternion(1.0f, 2.0f, 3.0f, 4.0f);
        Debug.Log(quaternion.ToString()); // output displayed as: "(1.00000, 2.00000, 3.00000, 4.00000)"
    }
}
```
