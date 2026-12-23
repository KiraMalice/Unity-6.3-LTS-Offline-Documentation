---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WindZone-windPulseMagnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WindZone-windPulseMagnitude.html"
source_sha256: cff929197851d71b9fadebf54ea0c66920f031b0888d8578ce91dc0faa864bc1
---

# [WindZone](WindZone.md).windPulseMagnitude

[Switch to Manual](../Manual/class-WindZone.md "Go to WindZone Component in the Manual")

## Declaration

```csharp
public float windPulseMagnitude;
```

### Description

Defines how much the wind changes over time.

```csharp
// Creates a wind zone with the effect of a helicopter passing by
// Place this into an empty GameObject and move it over a tree
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var wind = gameObject.AddComponent<WindZone>();
        wind.mode = WindZoneMode.Spherical;
        wind.radius = 10.0f;
        wind.windMain = 3.0f;
        wind.windTurbulence = 0.5f;
        wind.windPulseMagnitude = 2.0f;
        wind.windPulseFrequency = 0.01f;
    }
}
```
