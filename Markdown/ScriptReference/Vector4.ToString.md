---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.ToString.html"
source_sha256: f2a085ba8d0097738c6612d397fa19614f5c74f6dd25a5c1fade4ba6d544a908
---

# [Vector4](Vector4.md).ToString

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

### Returns

**string**
A formatted string for this vector. Defaults to two digits displayed (format="F2").

### Description

Formats this vector as a string.

Defaults to two digits displayed (format="F2"). For more information, see Microsoft's documentation on [Standard numeric format strings](https://docs.microsoft.com/en-us/dotnet/standard/base-types/standard-numeric-format-strings#FFormatString).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Vector4 vector = new Vector4(1, 2, 3, 4);
        Debug.Log(vector.ToString()); // output displayed as: "(1.00, 2.00, 3.00, 4.00)"
    }
}
```
