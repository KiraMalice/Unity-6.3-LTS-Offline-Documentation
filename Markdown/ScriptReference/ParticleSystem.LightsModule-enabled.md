---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.LightsModule-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.LightsModule-enabled.html"
source_sha256: c6e548d6446c150402a4238293d5861cbe2f78a802876e9a5ff0d56d00e7da74
---

# [ParticleSystem.LightsModule](ParticleSystem.LightsModule.md).enabled

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool enabled;
```

### Description

Specifies whether the LightsModule is enabled or disabled.

Additional resources: [ParticleSystem.lights](ParticleSystem-lights.md).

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
