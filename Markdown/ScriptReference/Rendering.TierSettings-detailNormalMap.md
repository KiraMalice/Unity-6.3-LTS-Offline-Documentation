---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.TierSettings-detailNormalMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.TierSettings-detailNormalMap.html"
source_sha256: 906a83985228924a265382f38c267615ff4ed8b7c13626f19b76803e13ebdeae
---

# [TierSettings](Rendering.TierSettings.md).detailNormalMap

## Declaration

```csharp
public bool detailNormalMap;
```

### Description

Whether to sample a Detail Normal Map, if assigned.

Enabling or disabling this setting will add or remove the UNITY\_ENABLE\_DETAIL\_NORMALMAP shader compiler define. If disabled detail normal nap will be never sampled disregarding texture assignment.
