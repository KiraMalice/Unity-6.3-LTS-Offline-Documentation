---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule-enabled.html"
source_sha256: f270269f4a4853d2f4f59d18bcda5c777dcde592cb9477edb687ad33c083689b
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).enabled

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool enabled;
```

### Description

Specifies whether the ExternalForcesModule is enabled or disabled.

Additional resources: [ParticleSystem.externalForces](ParticleSystem-externalForces.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool moduleEnabled = true;
    public float hSliderValue = 10.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        GameObject wind = new GameObject("Wind", typeof(WindZone));
        wind.transform.parent = ps.transform;
        wind.transform.localPosition = new Vector3(-4.0f, 0.0f, 0.0f);
        wind.GetComponent<WindZone>().mode = WindZoneMode.Spherical;
    }

    void Update()
    {
        var externalForces = ps.externalForces;
        externalForces.enabled = moduleEnabled;
        externalForces.multiplier = hSliderValue;
    }

    void OnGUI()
    {
        moduleEnabled = GUI.Toggle(new Rect(25, 45, 100, 30), moduleEnabled, "Enabled");
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 85, 100, 30), hSliderValue, 0.0f, 100.0f);
    }
}
```
