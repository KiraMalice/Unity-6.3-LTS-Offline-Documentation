---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/lighting/reflection-probes-troubleshooting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/lighting/reflection-probes-troubleshooting.html"
source_sha256: 647c7afb22ea5f3f8164b0648fd190e4132d3d19144f0a91a58855a64d390b03
---

# Troubleshooting reflections

## Troubleshoot reflections suddenly appearing

Reflection probe blending lets you avoid a situation where a reflection suddenly appears on an object when it enters the probe box volume. When reflection probe blending is enabled, Unity gradually fades probe cubemaps in and out as the reflective object passes from one volume to the other.

URP supports reflection probe blending in all Rendering Paths.
