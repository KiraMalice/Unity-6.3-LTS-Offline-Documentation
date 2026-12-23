---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TextureSheetAnimationModule-startFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TextureSheetAnimationModule-startFrame.html"
source_sha256: c7d96d6d2ec9cd36f01dc3e66dbda472b19a8e41ac33af98dac6a17a0a821caa
---

# [ParticleSystem.TextureSheetAnimationModule](ParticleSystem.TextureSheetAnimationModule.md).startFrame

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve startFrame;
```

### Description

Define a random starting frame for the Texture sheet animation.

Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

```csharp
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float startFrame = 0.0f;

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
        tex.startFrame = startFrame;
    }

    void OnGUI()
    {
        startFrame = GUI.HorizontalSlider(new Rect(25, 25, 100, 30), startFrame, 0.0f, 7.0f);
    }
}
```
