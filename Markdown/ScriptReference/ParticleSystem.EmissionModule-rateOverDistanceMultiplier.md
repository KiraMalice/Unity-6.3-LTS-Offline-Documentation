---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.EmissionModule-rateOverDistanceMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.EmissionModule-rateOverDistanceMultiplier.html"
source_sha256: 88271970c5547e19a060175b6c981bf61da98d3568f58ece8f8aeafde12c9cec
---

# [ParticleSystem.EmissionModule](ParticleSystem.EmissionModule.md).rateOverDistanceMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float rateOverDistanceMultiplier;
```

### Description

Change the rate over distance multiplier.

This is more efficient than accessing the whole curve, if you only want to change the overall rate multiplier.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 5.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.simulationSpace = ParticleSystemSimulationSpace.World;

        var shape = ps.shape;
        shape.enabled = false;

        var emission = ps.emission;
        emission.rateOverTime = 0.0f;

        // add a sphere so we can see our transform position as it moves
        var sphere = GameObject.CreatePrimitive(PrimitiveType.Sphere);
        sphere.transform.parent = ps.transform;
    }

    void Update()
    {
        var emission = ps.emission;
        emission.rateOverDistanceMultiplier = hSliderValue;

        ps.transform.position = new Vector3(Mathf.Sin(Time.time) * 2.0f, 0.0f, 0.0f);
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 1.0f, 20.0f);
    }
}
```
