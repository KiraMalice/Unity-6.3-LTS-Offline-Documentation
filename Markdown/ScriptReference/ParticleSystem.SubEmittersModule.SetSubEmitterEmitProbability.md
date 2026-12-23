---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SubEmittersModule.SetSubEmitterEmitProbability.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SubEmittersModule.SetSubEmitterEmitProbability.html"
source_sha256: 590b89da1f6d18b1ed2bd83b691b2e79dfe1de11edd4715f8d47d7e4905e8b21
---

# [ParticleSystem.SubEmittersModule](ParticleSystem.SubEmittersModule.md).SetSubEmitterEmitProbability

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void SetSubEmitterEmitProbability(int index,
float emitProbability);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the sub-emitter you want to modify. |
| emitProbability | The probability value. |

### Description

Sets the probability that the sub-emitter emits particles.

Accepts a value from 0 to 1, where 0 is never and 1 is always.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // A simple particle material with no texture.
        var particleMaterial = new Material(Shader.Find("Particles/Standard Surface"));

        // Emit 1 particle per second.
        var particleSystemGameObject = new GameObject("Particle System");
        var particleSystemMain = particleSystemGameObject.AddComponent<ParticleSystem>();
        var emitMain = particleSystemMain.emission;
        emitMain.rateOverTime = 1;
        particleSystemGameObject.GetComponent<ParticleSystemRenderer>().material = particleMaterial;

        // Create a sub-emitter with a 10% chance to emit a red particle when "Particle System" emits.
        var subEmitterGo = new GameObject("Sub Emitter");
        subEmitterGo.transform.SetParent(particleSystemGameObject.transform);
        var subEmitter = subEmitterGo.AddComponent<ParticleSystem>();
        var emitSub = subEmitter.emission;
        emitSub.rateOverTime = 0;
        emitSub.burstCount = 1;
        emitSub.SetBurst(0, new ParticleSystem.Burst(0, 1));
        var mainModule = subEmitter.main;
        mainModule.startColor = Color.red;
        subEmitterGo.GetComponent<ParticleSystemRenderer>().material = particleMaterial;

        // Add the sub-emitter, and set the probability.
        var subEmittersModule = particleSystemMain.subEmitters;
        subEmittersModule.enabled = true;
        subEmittersModule.AddSubEmitter(subEmitter, ParticleSystemSubEmitterType.Birth, new ParticleSystemSubEmitterProperties(), 0.1f);
    }
}
```
