---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.GetEnabledVertexStreams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.GetEnabledVertexStreams.html"
source_sha256: a0630e835b5e6ae161a51868a75ec09d9dc057153380def2e8318ef07e90e022
---

**Method group is Obsolete**

# [ParticleSystemRenderer](ParticleSystemRenderer.md).GetEnabledVertexStreams

## Declaration

```csharp
Obsolete 


public ParticleSystemVertexStreams GetEnabledVertexStreams(ParticleSystemVertexStreams streams);
```

### Parameters

| Parameter | Description |
| --- | --- |
| streams | Streams to query. |

### Returns

**ParticleSystemVertexStreams**
The subset of the queried streams that are actually enabled.

### Description

Queries whether the Particle System renderer uses a particular set of vertex streams.

Additional resources: ParticleSystemRenderer.AreVertexStreamsEnabled, [ParticleSystemRenderer.SetActiveVertexStreams](ParticleSystemRenderer.SetActiveVertexStreams.md).
