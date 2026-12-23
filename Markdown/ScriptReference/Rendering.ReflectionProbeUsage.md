---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ReflectionProbeUsage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ReflectionProbeUsage.html"
source_sha256: 39da6c6a13410f18c220b8e3eac4d44ff1ecffe3fcf90c6dc7d31570d8141e35
---

# ReflectionProbeUsage

enumeration

## Declaration

```csharp

```

### Description

Reflection Probe usage.

### Properties

| Property | Description |
| --- | --- |
| [Off](Rendering.ReflectionProbeUsage.Off.md) | Reflection probes are disabled, skybox will be used for reflection. |
| [BlendProbes](Rendering.ReflectionProbeUsage.BlendProbes.md) | Reflection probes are enabled. Blending occurs only between probes, useful in indoor environments. The renderer will use default reflection if there are no reflection probes nearby, but no blending between default reflection and probe will occur. |
| [BlendProbesAndSkybox](Rendering.ReflectionProbeUsage.BlendProbesAndSkybox.md) | Reflection probes are enabled. Blending occurs between probes or probes and default reflection, useful for outdoor environments. |
| [Simple](Rendering.ReflectionProbeUsage.Simple.md) | Reflection probes are enabled, but no blending will occur between probes when there are two overlapping volumes. |
