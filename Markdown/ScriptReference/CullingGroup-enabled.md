---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroup-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroup-enabled.html"
source_sha256: e20aa5dfee56237f6715af22347d2a6779e851ee03e7f637e5a93865238a8645
---

# [CullingGroup](CullingGroup.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

Pauses culling group execution.

No events will be sent when the culling group is disabled. No state is cleared when disabling the culling group thus when you re-enable it, it will send visibility events relative to the last frame it was active on.
