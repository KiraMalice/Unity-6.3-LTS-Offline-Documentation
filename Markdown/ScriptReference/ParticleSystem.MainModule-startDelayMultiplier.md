---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-startDelayMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-startDelayMultiplier.html"
source_sha256: 75cfd2e72db7f30c7146c3bd47073e1025aacecf74c6f8e50869aa438cf5d6e0
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).startDelayMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float startDelayMultiplier;
```

### Description

A multiplier for [ParticleSystem.MainModule.startDelay](ParticleSystem.MainModule-startDelay.md) in seconds.

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall start delay multiplier.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    private bool restart;
    public float hSliderValue = 0.0F;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        if (restart)
        {
            ps.Stop();
            ps.Clear();

            var main = ps.main;
            main.startDelayMultiplier = hSliderValue;

            ps.Play();

            restart = false;
        }
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 0.0F, 5.0F);
        restart = GUI.Button(new Rect(25, 75, 100, 30), "Restart");
    }
}
```
