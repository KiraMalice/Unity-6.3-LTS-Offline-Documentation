---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-spotAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-spotAngle.html"
source_sha256: 0534ba49d6f4018c5f5d4669e5ca69834044e14e6af3749193afdd534501bad2
---

# [Light](Light.md).spotAngle

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public float spotAngle;
```

### Description

The angle of the spot light's cone in degrees.

This is used primarily for [LightType.Spot](LightType.Spot.md) lights and has no effect for [LightType.Point](LightType.Point.md) lights
Additional resources: [Light component](../Manual/class-Light.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Change spot angle randomly between 'minAngle' and 'maxAngle'
    // each 'interval' seconds.

    float interval = 0.3f;
    float minAngle = 10;
    float maxAngle = 90;
    float timeLeft;

    Light lt;


    void Start()
    {
        lt = GetComponent<Light>();
        lt.type = LightType.Spot;

        timeLeft = interval;
    }

    void Update()
    {
        timeLeft -= Time.deltaTime;

        if (timeLeft < 0.0)
        {
            // time to change!
            timeLeft = interval;
            lt.spotAngle = Random.Range(minAngle, maxAngle);
        }
    }
}
```
