---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TextureSheetAnimationModule-fps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TextureSheetAnimationModule-fps.html"
source_sha256: ecab48ff8253fc17296dd57ea5f53bc330d91d530303a9a430fa9aa1bf9c094d
---

# [ParticleSystem.TextureSheetAnimationModule](ParticleSystem.TextureSheetAnimationModule.md).fps

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float fps;
```

### Description

Control how quickly the animation plays.

The system uses this property when [ParticleSystem.TextureSheetAnimationModule.timeMode](ParticleSystem.TextureSheetAnimationModule-timeMode.md) is set to FPS.

```csharp
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float fps = 30.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startLifetimeMultiplier = 2.0f;

        var tex = ps.textureSheetAnimation;
        tex.enabled = true;
        tex.timeMode = ParticleSystemAnimationTimeMode.FPS;
        tex.numTilesX = 4;
        tex.numTilesY = 2;
    }

    void Update()
    {
        var tex = ps.textureSheetAnimation;
        tex.fps = fps;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 20, 100, 30), "FPS");

        fps = GUI.HorizontalSlider(new Rect(125, 25, 100, 30), fps, 1.0f, 60.0f);
    }
}
```
