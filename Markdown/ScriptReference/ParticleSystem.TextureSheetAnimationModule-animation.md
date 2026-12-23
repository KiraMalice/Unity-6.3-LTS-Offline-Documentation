---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TextureSheetAnimationModule-animation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TextureSheetAnimationModule-animation.html"
source_sha256: 822b65d0a692f1fd6a9141f0cfb27a13195430662c709c1bee969d714a5fa7c0
---

# [ParticleSystem.TextureSheetAnimationModule](ParticleSystem.TextureSheetAnimationModule.md).animation

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemAnimationType animation;
```

### Description

Specifies the animation type.

```csharp
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public ParticleSystemAnimationType animType;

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
        tex.animation = animType;
    }

    void OnGUI()
    {
        animType = (ParticleSystemAnimationType)GUI.SelectionGrid(new Rect(25, 25, 300, 30), (int)animType, new GUIContent[] { new GUIContent("WholeSheet"), new GUIContent("SingleRow") }, 2);
    }
}
```
