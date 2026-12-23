---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpeedTreeImporter-enableSettingOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpeedTreeImporter-enableSettingOverride.html"
source_sha256: 61c4924cf927a39e5e9b8096e3319500dae3d26d6336aa47dad173b91f50a1d5
---

# [SpeedTreeImporter](SpeedTreeImporter.md).enableSettingOverride

[Switch to Manual](../Manual/class-SpeedTreeImporter.md "Go to SpeedTreeImporter Component in the Manual")

## Declaration

```csharp
public bool[] enableSettingOverride;
```

### Description

Gets and sets an array of booleans to customize importer settings for a specific LOD.

The number of elements in this array must match the number of LODs in the model.  
  
The following are the per-LOD settings:

- `enableSettingOverride`
- [SpeedTreeImporter.LODHeights](SpeedTreeImporter.LODHeights.md)
- [SpeedTreeImporter.castShadows](SpeedTreeImporter-castShadows.md)
- [SpeedTreeImporter.receiveShadows](SpeedTreeImporter-receiveShadows.md)
- [SpeedTreeImporter.useLightProbes](SpeedTreeImporter-useLightProbes.md)
- [SpeedTreeImporter.enableBump](SpeedTreeImporter-enableBump.md)
- [SpeedTreeImporter.enableHue](SpeedTreeImporter-enableHue.md)
- [SpeedTreeImporter.enableSubsurface](SpeedTreeImporter-enableSubsurface.md)
- [SpeedTreeImporter.windQualities](SpeedTreeImporter-windQualities.md)

When a boolean in this array is set to `true`, [SpeedTreeImporter](SpeedTreeImporter.md) generates an additional material with the specified per-LOD settings and the corresponding LOD index.
You can use these settings to fine-tune the performance of the application, but consider that additional material generation comes with certain CPU and GPU performance trade-offs.
It is recommended to use settings override together with performance profiling tools to ensure meaningful performance gains.  
  
When the setting override for an LOD is not enabled, the material and mesh properties of the imported SpeedTree asset have the following settings:

- [SpeedTreeImporter.castShadowsByDefault](SpeedTreeImporter-castShadowsByDefault.md)
- [SpeedTreeImporter.receiveShadowsByDefault](SpeedTreeImporter-receiveShadowsByDefault.md)
- [SpeedTreeImporter.useLightProbesByDefault](SpeedTreeImporter-useLightProbesByDefault.md)
- [SpeedTreeImporter.enableBumpByDefault](SpeedTreeImporter-enableBumpByDefault.md)
- [SpeedTreeImporter.enableHueByDefault](SpeedTreeImporter-enableHueByDefault.md)
- [SpeedTreeImporter.enableSubsurfaceByDefault](SpeedTreeImporter-enableSubsurfaceByDefault.md)
- [SpeedTreeImporter.selectedWindQuality](SpeedTreeImporter-selectedWindQuality.md)

In other words, the `enableSettingOverride` overrides the '\*ByDefault' settings for a specific LOD level with the values in the per-LOD settings.
