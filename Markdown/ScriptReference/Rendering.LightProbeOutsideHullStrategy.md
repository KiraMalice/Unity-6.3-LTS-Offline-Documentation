---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightProbeOutsideHullStrategy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightProbeOutsideHullStrategy.html"
source_sha256: 142c703f4c9b15c432cb3223c1e4d6e49674139a0713170a6e89c85052bfa8ec
---

# LightProbeOutsideHullStrategy

enumeration

## Declaration

```csharp

```

### Description

Defines the way Unity chooses a probe to light a Renderer that is lit by Light Probes but positioned outside the bounds of the Light Probe tetrahedral hull.

When a Renderer that is lit by Light Probes is positioned outside the bounds of a Light Probe tetrahedral hull, there are two different approaches Unity can use to light that Renderer. Unity can either search for the probe closest to that Renderer (which is a resource-intensive process) or use the Ambient Probe. Configure this enum to determine which approach Unity uses in this situation.

### Properties

| Property | Description |
| --- | --- |
| [kLightProbeSearchTetrahedralHull](Rendering.LightProbeOutsideHullStrategy-kLightProbeSearchTetrahedralHull.md) | Defines the way Unity chooses a probe to light a Renderer that is lit by Light Probes but positioned outside the bounds of the Light Probe tetrahedral hull. |
| [kLightProbeUseAmbientProbe](Rendering.LightProbeOutsideHullStrategy-kLightProbeUseAmbientProbe.md) | Defines the way Unity chooses a probe to light a Renderer that is lit by Light Probes but positioned outside the bounds of the Light Probe tetrahedral hull. |
