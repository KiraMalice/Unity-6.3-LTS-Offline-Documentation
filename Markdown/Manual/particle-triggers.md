---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/particle-triggers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/particle-triggers.html"
source_sha256: 226aca270e4619027191cea485871b5dc61d3093e87661c71a5cf6685897ea4e
---

# Particle triggers

The Built-in Particle System’s [Triggers](PartSysTriggersModule.md) module allows you to access and modify particles based on their interaction with one or more Colliders in the Scene.

When you enable this module, the Particle System calls the [OnParticleTrigger()](../ScriptReference/MonoBehaviour.OnParticleTrigger.md) callback on attached scripts, which you can use to access lists of particles depending on where they are in respect to the Colliders in the Scene.
