---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WindZone-windPulseFrequency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WindZone-windPulseFrequency.html"
source_sha256: e88c7d9c8c393f9924cddbcb7fd1a663f7e9f5149a338dd338609ded31462d39
---

# [WindZone](WindZone.md).windPulseFrequency

[Switch to Manual](../Manual/class-WindZone.md "Go to WindZone Component in the Manual")

## Declaration

```csharp
public float windPulseFrequency;
```

### Description

Defines the frequency of the wind changes.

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
