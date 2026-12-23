---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbeGroup-dering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbeGroup-dering.html"
source_sha256: 317d2063e98f903cd0cc4eb6abac6908335fe4b753786dcbb6df421c5a84ef2f
---

# [LightProbeGroup](LightProbeGroup.md).dering

[Switch to Manual](../Manual/class-LightProbeGroup.md "Go to LightProbeGroup Component in the Manual")

## Declaration

```csharp
public bool dering;
```

### Description

Removes ringing from probes if enabled (Editor only).

Ringing is an artifact that can occur on probes if they are subject to drastic changes in lighting. Light may overshoot and appear in the opposite end of the probe. This feature can remove ringing on probes if enabled, but may reduce overall contrast.
