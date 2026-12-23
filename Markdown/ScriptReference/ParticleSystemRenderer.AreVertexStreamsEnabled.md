---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.AreVertexStreamsEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.AreVertexStreamsEnabled.html"
source_sha256: 94e7804d3e452b3a8eefe955c7af74ea2be5dbc37a3b864bfa22ef61f9470202
---

**Method group is Obsolete**

# [ParticleSystemRenderer](ParticleSystemRenderer.md).AreVertexStreamsEnabled

## Declaration

```csharp
Obsolete 


public bool AreVertexStreamsEnabled(ParticleSystemVertexStreams streams);
```

### Parameters

| Parameter | Description |
| --- | --- |
| streams | Streams to query. |

### Returns

**bool**
`true` if the queried streams are enabled. Returns `false` otherwise.

### Description

Query whether the Particle System Renderer uses a particular set of vertex streams.

Additional resources: ParticleSystemRenderer.GetEnabledVertexStreams, [ParticleSystemRenderer.SetActiveVertexStreams](ParticleSystemRenderer.SetActiveVertexStreams.md).
