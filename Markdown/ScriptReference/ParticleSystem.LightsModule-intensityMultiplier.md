---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.LightsModule-intensityMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.LightsModule-intensityMultiplier.html"
source_sha256: 0c53e899c290bbef7f72f033bb8237d3b1528b2600a170ed7445925aa5061ff7
---

# [ParticleSystem.LightsModule](ParticleSystem.LightsModule.md).intensityMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float intensityMultiplier;
```

### Description

Intensity multiplier.

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall intensity multiplier.
Additional resources: [ParticleSystem.LightsModule.intensity](ParticleSystem.LightsModule-intensity.md).

```csharp
using UnityEngine;
using System.Collections;

// For best results, use Deferred Rendering (see Camera settings)
[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public Light lightPrefab;     // Provide a light Prefab in the inspector (eg a default Point Light)
    public float hSliderValueIntensity = 1.0f;
    public float hSliderValueRange = 1.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
        ps.transform.localRotation = Quaternion.Euler(0.0f, 0.0f, 45.0f);

        var shape = ps.shape;
        shape.shapeType = ParticleSystemShapeType.Circle;

        var lights = ps.lights;
        lights.enabled = true;
        lights.light = lightPrefab;
        lights.ratio = 1.0f;
        lights.maxLights = 1000;

        // plane to receive lights
        var plane = GameObject.CreatePrimitive(PrimitiveType.Plane);
        plane.transform.parent = ps.transform;
        plane.transform.localPosition = new Vector3(0.0f, 0.0f, 3.0f);
        plane.transform.localScale = new Vector3(20.0f, 20.0f, 20.0f);
        plane.transform.localRotation = Quaternion.Euler(-90.0f, 0.0f, 0.0f);

        var material = new Material(Shader.Find("Standard"));
        material.color = new Color(0.1f, 0.1f, 0.1f, 1.0f);
        plane.GetComponent<MeshRenderer>().material = material;
    }

    void Update()
    {
        var lights = ps.lights;
        lights.intensityMultiplier = hSliderValueIntensity;
        lights.rangeMultiplier = hSliderValueRange;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Intensity");
        GUI.Label(new Rect(25, 80, 100, 30), "Range");
        hSliderValueIntensity = GUI.HorizontalSlider(new Rect(95, 45, 100, 30), hSliderValueIntensity, 0.0f, 10.0f);
        hSliderValueRange = GUI.HorizontalSlider(new Rect(95, 85, 100, 30), hSliderValueRange, 0.0f, 10.0f);
    }
}
```
