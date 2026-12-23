---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-useUnscaledTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-useUnscaledTime.html"
source_sha256: d4edae02ddb4f1abfdc3f880e40e4ebaa7dbe762e02a04c4d49b83f8087fcc12
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).useUnscaledTime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool useUnscaledTime;
```

### Description

When true, use the unscaled delta time to simulate the Particle System. Otherwise, use the scaled delta time.

This is useful for playing effects whilst the game is paused and [[Time.timeScale] is set to zero.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 1.0f;
    public bool useUnscaledTime = false;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var main = ps.main;
        main.useUnscaledTime = useUnscaledTime;

        Time.timeScale = hSliderValue;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Time Scale");
        hSliderValue = GUI.HorizontalSlider(new Rect(105, 45, 100, 30), hSliderValue, 0.0F, 10.0F);
        useUnscaledTime = GUI.Toggle(new Rect(25, 75, 100, 30), useUnscaledTime, "Use Unscaled Time");
    }
}
```
