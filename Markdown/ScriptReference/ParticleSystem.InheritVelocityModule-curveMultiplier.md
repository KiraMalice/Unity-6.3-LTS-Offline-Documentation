---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.InheritVelocityModule-curveMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.InheritVelocityModule-curveMultiplier.html"
source_sha256: 3eeba1fed22e99c4412454837a7b80d65a36a75ba38f0e5bf8d96ae5b211616b
---

# [ParticleSystem.InheritVelocityModule](ParticleSystem.InheritVelocityModule.md).curveMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float curveMultiplier;
```

### Description

Change the curve multiplier.

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall curve multiplier.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool moduleEnabled = true;
    public float hSliderValue = 5.0f;
    public ParticleSystemInheritVelocityMode inheritMode;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.simulationSpace = ParticleSystemSimulationSpace.World; // rate over distance only works for world space simulations

        // add a sphere so we can see our transform position as it moves
        var sphere = GameObject.CreatePrimitive(PrimitiveType.Sphere);
        sphere.transform.parent = ps.transform;
    }

    void Update()
    {
        var inheritVelocity = ps.inheritVelocity;
        inheritVelocity.enabled = moduleEnabled;
        inheritVelocity.curveMultiplier = hSliderValue;
        inheritVelocity.mode = inheritMode;

        ps.transform.position = new Vector3(Mathf.Sin(Time.time * 2.0f) * 2.0f, 0.0f, 0.0f);
    }

    void OnGUI()
    {
        moduleEnabled = GUI.Toggle(new Rect(25, 45, 100, 30), moduleEnabled, "Enabled");
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 85, 100, 30), hSliderValue, 0.0f, 10.0f);
        inheritMode = (ParticleSystemInheritVelocityMode)GUI.SelectionGrid(new Rect(25, 125, 300, 30), (int)inheritMode, new GUIContent[] { new GUIContent("Initial"), new GUIContent("Current") }, 2);
    }
}
```
