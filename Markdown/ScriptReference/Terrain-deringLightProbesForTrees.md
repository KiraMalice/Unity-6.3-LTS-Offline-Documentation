---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-deringLightProbesForTrees.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-deringLightProbesForTrees.html"
source_sha256: 1224ff04d366239598eefc80f6852f6c298ab2329fb3bfcae7e50f0aa7ed76b0
---

# [Terrain](Terrain.md).deringLightProbesForTrees

## Declaration

```csharp
public bool deringLightProbesForTrees;
```

### Description

Removes ringing from light probes on Tree Editor trees (Editor only).

Ringing is an artifact that can occur on probes if they are subject to drastic changes in lighting. Light may overshoot and appear in the opposite end of the probe. This feature can remove ringing on probes if enabled, but may reduce overall contrast.
