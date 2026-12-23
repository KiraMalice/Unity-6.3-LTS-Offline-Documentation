---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TextureSheetAnimationModule-cycleCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TextureSheetAnimationModule-cycleCount.html"
source_sha256: ed7f0de33f7e3ca497baad22f279a2234ad1f1e5f7b591dfb04d9bf3c4302c1b
---

# [ParticleSystem.TextureSheetAnimationModule](ParticleSystem.TextureSheetAnimationModule.md).cycleCount

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public int cycleCount;
```

### Description

Specifies how many times the animation loops during the lifetime of the particle.

```csharp
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float cycleCount = 1.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startLifetimeMultiplier = 2.0f;

        var tex = ps.textureSheetAnimation;
        tex.enabled = true;
        tex.numTilesX = 4;
        tex.numTilesY = 2;
    }

    void Update()
    {
        var tex = ps.textureSheetAnimation;
        tex.cycleCount = (int)cycleCount;
    }

    void OnGUI()
    {
        cycleCount = GUI.HorizontalSlider(new Rect(25, 25, 100, 30), cycleCount, 0.1f, 5.0f);
    }
}
```
