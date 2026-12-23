---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-lightProbeOutsideHullStrategy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-lightProbeOutsideHullStrategy.html"
source_sha256: ea626c97a4e46d9fa03223e4d88ec894c9edbc0b82393b979c94c6b39b8f0753
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).lightProbeOutsideHullStrategy

## Declaration

```csharp
public static Rendering.LightProbeOutsideHullStrategy lightProbeOutsideHullStrategy;
```

### Description

Defines the way Unity chooses a probe to light a Renderer that is lit by Light Probes but positioned outside the bounds of the Light Probe tetrahedral hull.

When a Renderer that is lit by Light Probes is positioned outside the bounds of a Light Probe tetrahedral hull, there are two different approaches Unity can use to light that Renderer. Unity can either search for the probe closest to that Renderer (which is a resource-intensive process) or use the Ambient Probe. Configure this enum to determine which approach Unity uses in this situation.
