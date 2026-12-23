---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.GetMeshWeightings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.GetMeshWeightings.html"
source_sha256: 14d3dc925daa02bb6147c2fb63544b3c36e69cfece5cdf0af73ad231965da959
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).GetMeshWeightings

## Declaration

```csharp
public int GetMeshWeightings(out float[] weightings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| weightings | An array this function populates with the list of Mesh weightings the ParticleSystemRenderer uses for particle Mesh selection. If the array is smaller than the number of weights, this function cannot populate it with every weight. If the array is larger than the number of weights, this function ignores indices greater than the number of weights. Use [ParticleSystemRenderer.meshCount](ParticleSystemRenderer-meshCount.md) to get the number of Meshes, and thus weights, the ParticleSystemRenderer has. |

### Returns

**int**
The number of weights this function wrote to the destination array.

### Description

Gets the array of Mesh weightings to use when randomly selecting particle meshes.

Additional resources: [ParticleSystemRenderer.meshDistribution](ParticleSystemRenderer-meshDistribution.md).
