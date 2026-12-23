---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.LightsModule-light.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.LightsModule-light.html"
source_sha256: 53b5eb129c8b65b666241d76e7e52d83e07d6a1d2509e70a8c845da22617dcac
---

# [ParticleSystem.LightsModule](ParticleSystem.LightsModule.md).light

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Light light;
```

### Description

Select what Light Prefab you want to base your particle lights on.

Additional resources: [Light](Light.md).

```csharp
using UnityEngine;
using System.Collections;

// For best results, use Deferred Rendering (see Camera settings)
[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public Light lightPrefab;     // Provide a light Prefab in the inspector (eg a default Point Light)
    public bool moduleEnabled = true;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
        ps.transform.localRotation = Quaternion.Euler(0.0f, 0.0f, 45.0f);

        var shape = ps.shape;
        shape.shapeType = ParticleSystemShapeType.Circle;

        var lights = ps.lights;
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
        lights.enabled = moduleEnabled;
    }

    void OnGUI()
    {
        moduleEnabled = GUI.Toggle(new Rect(25, 45, 200, 30), moduleEnabled, "Enabled");
    }
}
```
