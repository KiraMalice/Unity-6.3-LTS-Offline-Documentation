---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule-multiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule-multiplier.html"
source_sha256: 9d79c800d999a37612cf57ab5e417dab7b70eab1daf78d93af891be619dbaa30
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).multiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float multiplier;
```

### Description

Multiplies the magnitude of external forces affecting the particles.

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall force multiplier.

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
