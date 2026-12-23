---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LODGroup-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LODGroup-enabled.html"
source_sha256: 4b8e284b329cbb1bfa06795859e76f8751ea98a8660f1e710613c5606a7eaea8
---

# [LODGroup](LODGroup.md).enabled

[Switch to Manual](../Manual/class-LODGroup.md "Go to LODGroup Component in the Manual")

## Declaration

```csharp
public bool enabled;
```

### Description

Allows you to enable or disable the LODGroup.

When enabled, the LODGroup manages which Renderer(s) to display or fade between based on the [LOD](LOD.md) settings assigned to the LODGroup. If you disable the LODGroup, it performs no action and all the Renderers in the group become enabled.
