---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color.ToString.html"
source_sha256: 5c04cbd1ef48f1a48fe03d054e427d9bd4a8fb8c8a31ce7e0eede23eb30bcead
---

# [Color](Color.md).ToString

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

Returns a formatted string of this color.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Color color = Color.magenta;

        // Print "RGBA(1.000, 0.000, 1.000, 1.000)"
        print(color.ToString());

        color = new Color(Random.value, Random.value, Random.value, 1.0f);

        // Print for example "RGBA(0.36183, 0.49653, 0.04036, 1.00000)"
        // "F5" sets the format to 5 floating point digits  
        print(color.ToString("F5"));
    }
}
```
