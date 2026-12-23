---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TextureSheetAnimationModule-rowIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TextureSheetAnimationModule-rowIndex.html"
source_sha256: 480a96f7da189fa94c7abef45141c6baef37c2d4d7664c977fd90e3d7a77614c
---

# [ParticleSystem.TextureSheetAnimationModule](ParticleSystem.TextureSheetAnimationModule.md).rowIndex

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public int rowIndex;
```

### Description

Explicitly select which row of the Texture sheet to use. The system uses this property when [ParticleSystem.TextureSheetAnimationModule.rowMode](ParticleSystem.TextureSheetAnimationModule-rowMode.md) is set to Custom.

```csharp
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool useRandomRow = true;
    public int row = 0;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startLifetimeMultiplier = 2.0f;

        var tex = ps.textureSheetAnimation;
        tex.enabled = true;
        tex.numTilesX = 4;
        tex.numTilesY = 2;
        tex.animation = ParticleSystemAnimationType.SingleRow;
    }

    void Update()
    {
        var tex = ps.textureSheetAnimation;
        tex.rowMode = ParticleSystemAnimationRowMode.Custom;
        tex.rowIndex = row;
    }

    void OnGUI()
    {
        useRandomRow = GUI.Toggle(new Rect(25, 20, 100, 30), useRandomRow, "Use Random Row");

        if (useRandomRow == false)
        {
            GUI.Label(new Rect(25, 60, 100, 30), "Row Index");
            row = (int)GUI.HorizontalSlider(new Rect(125, 65, 100, 30), (float)row, 0.0f, 1.0f);
        }
    }
}
```
