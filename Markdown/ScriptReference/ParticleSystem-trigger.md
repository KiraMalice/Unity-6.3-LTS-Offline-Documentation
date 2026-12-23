---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-trigger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-trigger.html"
source_sha256: 6adc84afb113065eb6535127fa1e3c192b19da2ebbe9afae2ddc479c85682128
---

# [ParticleSystem](ParticleSystem.md).trigger

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.TriggerModule trigger;
```

### Description

Script interface for the TriggerModule of a Particle System.

This module is useful for killing particles when they touch a set of collision shapes, or for calling a script command to let you apply custom particle behaviors when the trigger is activated.  
  
The example code for [MonoBehaviour.OnParticleTrigger](MonoBehaviour.OnParticleTrigger.md) shows how the callback type action works.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.
