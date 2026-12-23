---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WindZone-windTurbulence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WindZone-windTurbulence.html"
source_sha256: 5f0f5088b3a56f1e9402e480d6a7f0344f60614207107ec26945c13f5446ca23
---

# [WindZone](WindZone.md).windTurbulence

[Switch to Manual](../Manual/class-WindZone.md "Go to WindZone Component in the Manual")

## Declaration

```csharp
public float windTurbulence;
```

### Description

The turbulence wind force.

Produces a rapidly changing wind pressure.

```csharp
// Creates a wind zone to produce a softly changing general wind
// Just place this into an empty game object
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var wind = gameObject.AddComponent<WindZone>();
        wind.mode = WindZoneMode.Directional;
        wind.windMain = 0.70f;
        wind.windTurbulence = 0.1f;
        wind.windPulseMagnitude = 2.0f;
        wind.windPulseFrequency = 0.25f;
    }
}
```
