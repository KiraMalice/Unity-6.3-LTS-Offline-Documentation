---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.ToString.html"
source_sha256: 4cd26ccdb70b6924ca882fee503c26207be9efe75ee567709bcb3a64b5d7558a
---

# [Vector2](Vector2.md).ToString

## Declaration

```csharp
public string ToString();
```

### Returns

**string**
A formatted string representation of this vector.

### Description

Formats this vector as a string.

Defaults to two digits displayed (format="F2"). For more information, see Microsoft's documentation on [Standard numeric format strings](https://docs.microsoft.com/en-us/dotnet/standard/base-types/standard-numeric-format-strings#FFormatString).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Vector2 vector = new Vector2(1, 2);
        Debug.Log(vector.ToString()); // output displayed as: "(1.00, 2.00)"
    }
}
```

---

## Declaration

```csharp
public string ToString(string format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | A numeric format string. |

### Returns

**string**
A formatted string representation of this vector.

### Description

Formats this vector as a string, using a given numeric format.

---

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
A formatted string representation of this vector.

### Description

Formats this vector as a string, using a given numeric format and culture-specific formatting.
