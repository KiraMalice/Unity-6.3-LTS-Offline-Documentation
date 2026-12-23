---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule-multiplierCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule-multiplierCurve.html"
source_sha256: 47afb5e65ef669490df34fab7c66f4fef24f76138c971dfb0732e2afcf8d735d
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).multiplierCurve

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve multiplierCurve;
```

### Description

Multiplies the magnitude of applied external forces.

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
        externalForces.multiplierCurve = hSliderValue;
    }

    void OnGUI()
    {
        moduleEnabled = GUI.Toggle(new Rect(25, 45, 100, 30), moduleEnabled, "Enabled");
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 85, 100, 30), hSliderValue, 0.0f, 100.0f);
    }
}
```
