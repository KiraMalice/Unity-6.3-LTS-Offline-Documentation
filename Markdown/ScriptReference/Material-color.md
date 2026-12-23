---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-color.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-color.html"
source_sha256: 1991e663af2d522db7cbd63663677e5adedd5dc1c3f935be8d3cbd427a312feb
---

# [Material](Material.md).color

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Color color;
```

### Description

The main color property of the Material.

By default, Unity considers a color with the property name name `"_Color"` to be the main color. Use the `[MainColor]` [ShaderLab Properties attribute](../Manual/SL-Properties.md) to make Unity consider a color with a different property name to be the main color.  
  
This is the same as calling [GetColor](Material.GetColor.md) or [SetColor](Material.SetColor.md) with the property name of the main color as a parameter.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Fade the color from red to green
    // back and forth over the defined duration

    Color colorStart = Color.red;
    Color colorEnd = Color.green;
    float duration = 1.0f;
    Renderer rend;

    void Start()
    {
        rend = GetComponent<Renderer> ();
    }

    void Update()
    {
        float lerp = Mathf.PingPong(Time.time, duration) / duration;
        rend.material.color = Color.Lerp(colorStart, colorEnd, lerp);
    }
}
```
