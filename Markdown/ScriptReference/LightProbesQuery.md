---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbesQuery.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbesQuery.html"
source_sha256: 53a60a19c55dbc59107c2e00f43ae5f830b9b7bcf5e1f8b682da96efc7d909ee
---

# LightProbesQuery

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Thread-safe struct for batch sampling Light Probes in a Scene.

This struct allows for sampling Light Probes from a job or a thread. If you load a scene additively, you must call LightProbes.Tetrahedralize to include its Light Probes in the batch sample.

### Properties

| Property | Description |
| --- | --- |
| [IsCreated](LightProbesQuery.IsCreated.md) | This property indicates whether target query data is valid. |

### Constructors

| Constructor | Description |
| --- | --- |
| [LightProbesQuery](LightProbesQuery-ctor.md) | "Constructor for creating Light Probe sample queries." |

### Public Methods

| Method | Description |
| --- | --- |
| [CalculateInterpolatedLightAndOcclusionProbe](LightProbesQuery.CalculateInterpolatedLightAndOcclusionProbe.md) | Calculate light probe and occlusion probe at the given world space position. |
| [CalculateInterpolatedLightAndOcclusionProbes](LightProbesQuery.CalculateInterpolatedLightAndOcclusionProbes.md) | Calculate light probes and occlusion probes at the given world space positions. |
| [Dispose](LightProbesQuery.Dispose.md) | Use this method to clean up the memory this query references. |
