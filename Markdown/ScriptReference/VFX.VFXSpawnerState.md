---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXSpawnerState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXSpawnerState.html"
source_sha256: 1b44a8615fb895d7817fca5208e609c3d9e9c801798f6908f4f1169a030d6d80
---

# VFXSpawnerState

class in
UnityEngine.VFX

## Declaration

```csharp

```

### Description

The spawn state of a Spawn system.

This class is useful for debugging a Visual Effect's spawner. For example, you can see if the effect is currently playing, the number of loops the spawner has processed, as well as the current [state](VFX.VFXSpawnerLoopState.md) of the spawner.  
  
 To access the state of a Visual Effect's Spawn system, either use [VisualEffect.GetSpawnSystemInfo](VFX.VisualEffect.GetSpawnSystemInfo.md) or, in a class that inherits from [VFXSpawnerCallbacks](VFX.VFXSpawnerCallbacks.md), override the [OnUpdate](VFX.VFXSpawnerCallbacks.OnUpdate.md) method.

```csharp
using UnityEngine;
using UnityEngine.VFX;

class ConstantRateEquivalent : VFXSpawnerCallbacks
{
    public class InputProperties
    {
        [Min(0), Tooltip("Sets the number of particles to spawn per second.")]
        public float Rate = 10;
    }

    static private readonly int rateID = Shader.PropertyToID("Rate");

    public sealed override void OnPlay(VFXSpawnerState state, VFXExpressionValues vfxValues, VisualEffect vfxComponent)
    {
    }

    public sealed override void OnUpdate(VFXSpawnerState state, VFXExpressionValues vfxValues, VisualEffect vfxComponent)
    {
        if (state.playing)
        {
            float currentRate = vfxValues.GetFloat(rateID);
            state.spawnCount += currentRate * state.deltaTime;
        }
    }

    public sealed override void OnStop(VFXSpawnerState state, VFXExpressionValues vfxValues, VisualEffect vfxComponent)
    {
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [delayAfterLoop](VFX.VFXSpawnerState-delayAfterLoop.md) | The current delay time that the VFXSpawner waits for after it finishes a loop. |
| [delayBeforeLoop](VFX.VFXSpawnerState-delayBeforeLoop.md) | The current delay time that the VFXSpawner waits for before it starts a loop. |
| [deltaTime](VFX.VFXSpawnerState-deltaTime.md) | The current delta time. |
| [loopCount](VFX.VFXSpawnerState-loopCount.md) | The current loop count. |
| [loopDuration](VFX.VFXSpawnerState-loopDuration.md) | The duration of the looping state. |
| [loopIndex](VFX.VFXSpawnerState-loopIndex.md) | The current index of loop. |
| [loopState](VFX.VFXSpawnerState-loopState.md) | The current state of VFXSpawnerState. |
| [newLoop](VFX.VFXSpawnerState-newLoop.md) | This boolean indicates if a new loop has just started. |
| [playing](VFX.VFXSpawnerState-playing.md) | The current playing state. |
| [spawnCount](VFX.VFXSpawnerState-spawnCount.md) | The current Spawn count. |
| [totalTime](VFX.VFXSpawnerState-totalTime.md) | The accumulated delta time since the last Play event. |
| [vfxEventAttribute](VFX.VFXSpawnerState-vfxEventAttribute.md) | Gets the modifiable current event attribute (Read Only). |
