---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpeedTreeImporter-castShadowsByDefault.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpeedTreeImporter-castShadowsByDefault.html"
source_sha256: ab5bbc3fbf159a47f9b4715f9f40c84353a23039f212bd23cf590b0817f41e05
---

# [SpeedTreeImporter](SpeedTreeImporter.md).castShadowsByDefault

[Switch to Manual](../Manual/class-SpeedTreeImporter.md "Go to SpeedTreeImporter Component in the Manual")

## Declaration

```csharp
public bool castShadowsByDefault;
```

### Description

Gets and sets a boolean to toggle whether the imported SpeedTree casts shadows.

Setting this variable to `true` lets the rendering pipeline use the imported SpeedTree asset in the shadow passes and generate soft shadows for a more realistic final rendering result.  
  
To change this setting for a specific LOD, see [SpeedTreeImporter.castShadows](SpeedTreeImporter-castShadows.md) and [SpeedTreeImporter.enableSettingOverride](SpeedTreeImporter-enableSettingOverride.md).
