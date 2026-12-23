---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-textureSheetAnimation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-textureSheetAnimation.html"
source_sha256: fae89388d1a1dfad454412318dac541e6d34903971c1424edc5db91f59392fd4
---

# [ParticleSystem](ParticleSystem.md).textureSheetAnimation

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.TextureSheetAnimationModule textureSheetAnimation;
```

### Description

Script interface for the TextureSheetAnimationModule of a Particle System.

This module allows you to add animations to your particle textures. This is achieved by authoring flipbook textures.  
  
![](../../StaticFiles/ScriptRefImages/ParticleFlipbook.png)  
*A flipbook texture sheet that contains eight sub-images of the numbers 1-8 across two rows of four columns. The first row contains the numbers 1-4 and the second row contains the numbers 5-8.*  
  
Each numbered region represents a frame of the animation, and must be distributed evenly across the texture.
Select a variable below to see script examples. You may want to use this texture on your Particle System with each example, to see how the module works.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var ts = ps.textureSheetAnimation;
            ts.enabled = true;
        ts.numTilesX = 2;
        ts.rowMode = ParticleSystemAnimationRowMode.Random;
    }
}
```
