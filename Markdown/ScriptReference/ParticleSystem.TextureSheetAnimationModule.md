---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TextureSheetAnimationModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TextureSheetAnimationModule.html"
source_sha256: 78062d34eba25223061e671a9a029535da10e7f1c5c354e1fcfc5244c9727a47
---

# TextureSheetAnimationModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the TextureSheetAnimationModule.

This module allows you to add animations to your particle textures. To author an animation, you must use a flipbook Texture.  
  
![](../../StaticFiles/ScriptRefImages/ParticleFlipbook.png)  
*A flipbook texture sheet that contains eight sub-images of the numbers 1-8 across two rows of four columns. The first row contains the numbers 1-4 and the second row contains the numbers 5-8.*  
  
Each numbered region represents a frame of the animation, which you must distribute evenly across the Texture.
Select a variable below to see script examples. You may want to use this Texture on your Particle System with each example, to see how the module works.  
  
Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.textureSheetAnimation](ParticleSystem-textureSheetAnimation.md).

### Properties

| Property | Description |
| --- | --- |
| [animation](ParticleSystem.TextureSheetAnimationModule-animation.md) | Specifies the animation type. |
| [cycleCount](ParticleSystem.TextureSheetAnimationModule-cycleCount.md) | Specifies how many times the animation loops during the lifetime of the particle. |
| [enabled](ParticleSystem.TextureSheetAnimationModule-enabled.md) | Specifies whether the TextureSheetAnimationModule is enabled or disabled. |
| [fps](ParticleSystem.TextureSheetAnimationModule-fps.md) | Control how quickly the animation plays. |
| [frameOverTime](ParticleSystem.TextureSheetAnimationModule-frameOverTime.md) | A curve to control which frame of the Texture sheet animation to play. |
| [frameOverTimeMultiplier](ParticleSystem.TextureSheetAnimationModule-frameOverTimeMultiplier.md) | The frame over time mutiplier. |
| [mode](ParticleSystem.TextureSheetAnimationModule-mode.md) | Select whether the animated Texture information comes from a grid of frames on a single Texture, or from a list of Sprite objects. |
| [numTilesX](ParticleSystem.TextureSheetAnimationModule-numTilesX.md) | Defines the tiling of the Texture in the x-axis. |
| [numTilesY](ParticleSystem.TextureSheetAnimationModule-numTilesY.md) | Defines the tiling of the texture in the y-axis. |
| [rowIndex](ParticleSystem.TextureSheetAnimationModule-rowIndex.md) | Explicitly select which row of the Texture sheet to use. The system uses this property when ParticleSystem.TextureSheetAnimationModule.rowMode is set to Custom. |
| [rowMode](ParticleSystem.TextureSheetAnimationModule-rowMode.md) | Select how particles choose which row of a Texture Sheet Animation to use. |
| [speedRange](ParticleSystem.TextureSheetAnimationModule-speedRange.md) | Specify how particle speeds are mapped to the animation frames. |
| [spriteCount](ParticleSystem.TextureSheetAnimationModule-spriteCount.md) | The total number of sprites. |
| [startFrame](ParticleSystem.TextureSheetAnimationModule-startFrame.md) | Define a random starting frame for the Texture sheet animation. |
| [startFrameMultiplier](ParticleSystem.TextureSheetAnimationModule-startFrameMultiplier.md) | The starting frame multiplier. |
| [timeMode](ParticleSystem.TextureSheetAnimationModule-timeMode.md) | Select whether the system bases the playback on mapping a curve to the lifetime of each particle, by using the particle speeds, or if playback simply uses a constant frames per second. |
| [uvChannelMask](ParticleSystem.TextureSheetAnimationModule-uvChannelMask.md) | Choose which UV channels receive Texture animation. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSprite](ParticleSystem.TextureSheetAnimationModule.AddSprite.md) | Add a new Sprite. |
| [GetSprite](ParticleSystem.TextureSheetAnimationModule.GetSprite.md) | Get the Sprite at the given index. |
| [RemoveSprite](ParticleSystem.TextureSheetAnimationModule.RemoveSprite.md) | Remove a Sprite from the given index in the array. |
| [SetSprite](ParticleSystem.TextureSheetAnimationModule.SetSprite.md) | Set the Sprite at the given index. |
