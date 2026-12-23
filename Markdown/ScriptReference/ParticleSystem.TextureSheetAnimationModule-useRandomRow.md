---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TextureSheetAnimationModule-useRandomRow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TextureSheetAnimationModule-useRandomRow.html"
source_sha256: 645379b918320dbf5730c6222ca5a399092b21867d80cda6a361a12986529449
---

**Method group is Obsolete**

# [ParticleSystem.TextureSheetAnimationModule](ParticleSystem.TextureSheetAnimationModule.md).useRandomRow

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool useRandomRow;
```

### Description

Use a random row of the Texture sheet for each particle emitted.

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
        tex.useRandomRow = useRandomRow;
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
