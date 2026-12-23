---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TextureSheetAnimationModule-frameOverTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TextureSheetAnimationModule-frameOverTime.html"
source_sha256: fbc6061baf5db13d7c12863126e2e9c5f2115884fd3b5d23b4e4849ad9132dbd
---

# [ParticleSystem.TextureSheetAnimationModule](ParticleSystem.TextureSheetAnimationModule.md).frameOverTime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve frameOverTime;
```

### Description

A curve to control which frame of the Texture sheet animation to play.

The system uses this property when [ParticleSystem.TextureSheetAnimationModule.timeMode](ParticleSystem.TextureSheetAnimationModule-timeMode.md) is set to Curve.
Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

```csharp
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startLifetimeMultiplier = 2.0f;

        var tex = ps.textureSheetAnimation;
        tex.enabled = true;
        tex.numTilesX = 4;
        tex.numTilesY = 2;

        // A simple ping-pong curve.
        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.0f);
        curve.AddKey(0.5f, 1.0f);
        curve.AddKey(1.0f, 0.0f);

        // Apply the curve.
        tex.frameOverTime = new ParticleSystem.MinMaxCurve(1.0f, curve);
    }
}
```
