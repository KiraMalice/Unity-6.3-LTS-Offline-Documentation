---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-color.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-color.html"
source_sha256: 815d7d331ec2c4500eee4147294e0c89d78aab6f9728b4073ded3a822a5cf38d
---

# [Light](Light.md).color

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public Color color;
```

### Description

Specifies the color emitted by the light.

To modify the light intensity you change the light's color luminance.
Lights always add illumination, so a light with a black color is the same as no light at all.  
  
For more information, refer to [Light component](../Manual/class-Light.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Light lt;

    void Start()
    {
        lt = GetComponent<Light>();
    }

    // Darken the light completely over a period of 2 seconds.
    void Update()
    {
        lt.color -= (Color.white / 2.0f) * Time.deltaTime;
    }
}
```

Another example:

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Interpolate light color between two colors back and forth
    float duration = 1.0f;
    Color color0 = Color.red;
    Color color1 = Color.blue;

    Light lt;

    void Start()
    {
        lt = GetComponent<Light>();
    }

    void Update()
    {
        // set light color
        float t = Mathf.PingPong(Time.time, duration) / duration;
        lt.color = Color.Lerp(color0, color1, t);
    }
}
```
