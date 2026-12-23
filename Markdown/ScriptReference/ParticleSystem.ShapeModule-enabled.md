---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ShapeModule-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ShapeModule-enabled.html"
source_sha256: 5feeacb2451d41e1effc0f0ff3fafb3f4c743b1f42d4b20ca010ed3bfb0267d5
---

# [ParticleSystem.ShapeModule](ParticleSystem.ShapeModule.md).enabled

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool enabled;
```

### Description

Specifies whether the ShapeModule is enabled or disabled.

Additional resources: [ParticleSystem.shape](ParticleSystem-shape.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool moduleEnabled = true;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var shape = ps.shape;
        shape.enabled = moduleEnabled;
    }

    void OnGUI()
    {
        moduleEnabled = GUI.Toggle(new Rect(25, 25, 200, 30), moduleEnabled, "Enabled");
    }
}
```
