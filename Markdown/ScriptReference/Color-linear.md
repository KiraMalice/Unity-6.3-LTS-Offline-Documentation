---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-linear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-linear.html"
source_sha256: 8ce996d43a29b7d8730beee57d426966847948d8f6f5b9cef0caefc3fe4ee35b
---

# [Color](Color.md).linear

## Declaration

```csharp
public Color linear;
```

### Description

A color value in linear space converted from an sRGB value.

Colors are often expressed in sRGB [color space](../Manual/differences-linear-gamma-color-space.md). This property returns a color value in linear color space.
Unity applies an inverse sRGB gamma curve transformation to get the value.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color newColor = new Color(0.3f, 0.4f, 0.6f);
        print(newColor.linear);
    }
}
```
