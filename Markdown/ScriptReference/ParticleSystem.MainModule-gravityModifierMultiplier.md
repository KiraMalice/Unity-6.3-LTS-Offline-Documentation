---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-gravityModifierMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-gravityModifierMultiplier.html"
source_sha256: c9a29123995bd7cd2dccc4c530901fa74e8eb85f7968076a13aae8698f1d30c7
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).gravityModifierMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float gravityModifierMultiplier;
```

### Description

Change the gravity multiplier.

Changing this property is more efficient than accessing the entire curve ([ParticleSystem.MainModule.gravityModifier](ParticleSystem.MainModule-gravityModifier.md)), if you only want to change the overall gravity multiplier.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 0.0F;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var main = ps.main;
        main.gravityModifierMultiplier = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, -5.0F, 5.0F);
    }
}
```
