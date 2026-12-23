---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.DisableVertexStreams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.DisableVertexStreams.html"
source_sha256: 29227eed84bb4fa116aa3bb5aea60fe142b91ad6a1b97055ef4308c62744c409
---

**Method group is Obsolete**

# [ParticleSystemRenderer](ParticleSystemRenderer.md).DisableVertexStreams

## Declaration

```csharp
Obsolete 


public void DisableVertexStreams(ParticleSystemVertexStreams streams);
```

### Parameters

| Parameter | Description |
| --- | --- |
| streams | Streams to disable. |

### Description

Disable a set of vertex Shader streams on the Particle System Renderer.
The position stream is always enabled, and any attempts to remove it are ignored.

Additional resources: [ParticleSystemRenderer.SetActiveVertexStreams](ParticleSystemRenderer.SetActiveVertexStreams.md).
