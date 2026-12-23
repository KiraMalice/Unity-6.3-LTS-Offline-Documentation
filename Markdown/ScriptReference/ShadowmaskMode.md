---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShadowmaskMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShadowmaskMode.html"
source_sha256: 796133cad2a81901ee5b3ca22611d377e340d43148872a9277a59c6ce8408ba6
---

# ShadowmaskMode

enumeration

## Declaration

```csharp

```

### Description

The rendering mode of Shadowmask.

Set whether static shadow casters should be rendered into real-time shadow maps.  
  
 Additional resources: [QualitySettings.shadowmaskMode](QualitySettings-shadowmaskMode.md), [QualitySettings.shadowDistance](QualitySettings-shadowDistance.md).

### Properties

| Property | Description |
| --- | --- |
| [Shadowmask](ShadowmaskMode.Shadowmask.md) | Static shadow casters won't be rendered into real-time shadow maps. All shadows from static casters are handled via Shadowmasks and occlusion from Light Probes. |
| [DistanceShadowmask](ShadowmaskMode.DistanceShadowmask.md) | Static shadow casters will be rendered into real-time shadow maps. Shadowmasks and occlusion from Light Probes will only be used past the real-time shadow distance. |
