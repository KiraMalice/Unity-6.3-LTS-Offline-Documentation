---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CustomDataModule-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CustomDataModule-enabled.html"
source_sha256: dec5c9fe0f80b5e4188816b57c5bccae93299238b9cac96eeb5a8d504e3a804d
---

# [ParticleSystem.CustomDataModule](ParticleSystem.CustomDataModule.md).enabled

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool enabled;
```

### Description

Specifies whether the CustomDataModule is enabled or disabled.

Additional resources: [ParticleSystem.customData](ParticleSystem-customData.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool moduleEnabled;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var customData = ps.customData;
        customData.enabled = moduleEnabled;
    }

    void OnGUI()
    {
        moduleEnabled = GUI.Toggle(new Rect(25, 45, 100, 30), moduleEnabled, "Enabled");
    }
}
```
