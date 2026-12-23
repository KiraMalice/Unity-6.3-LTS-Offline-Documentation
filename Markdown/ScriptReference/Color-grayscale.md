---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-grayscale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-grayscale.html"
source_sha256: 74ef40893129cee84e0b468d3581727c7c6ab874e812a2c4566e64159452adc8
---

# [Color](Color.md).grayscale

## Declaration

```csharp
public float grayscale;
```

### Description

The grayscale value of the color. (Read Only)

Unity uses the following formula to calculate the grayscale value: `(0.299f * Color.r) + (0.587f * Color.g) + (0.114f * Color.b)`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color newColor = new Color(0.3f, 0.4f, 0.6f);
        print(newColor.grayscale);
    }
}
```
