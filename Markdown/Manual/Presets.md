---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/Presets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/Presets.html"
source_sha256: 0bb3728ce678cac1bd4afb7bf17521f66f53983440512a7a8de7d2ff29d09178
---

# Reusing settings with preset assets

Presets are assets that you can use to save and apply identical property settings across multiple components, assets, or Project Settings windows. You can also use presets to specify default settings for new components and default import settings.

You can only apply Presets in the Editor. Presets have no effect at runtime. You can use scripting to [support presets](SupportingPresets.md) in your own MonoBehaviour, ScriptableObject or ScriptedImporter classes.

| **Topic** | **Description** |
| --- | --- |
| **[Introduction to preset assets](presets-introduction.md)** | Use preset assets to reuse configurations and settings throughout your project. |
| **[Create presets assets](presets-creating-using.md)** | Save the property configuration of a component, asset, or Project Settings window. |
| **[Apply preset assets](presets-apply.md)** | Apply the configurations of a preset asset to a component, asset, or project setting. |
| **[Set default preset assets](presets-default.md)** | Set default preset assets to apply to every component or importer of a specific type every time you create one. |
| **[Apply default presets to assets by folder](DefaultPresetsByFolder.md)** | Apply default presets based on the location of an asset. |
| **[Add preset support to custom types](SupportingPresets.md)** | Add preset support for your own custom C# types. |

## Additional resources

- [Preset Manager](class-PresetManager.md)
- [Project Settings](comp-ManagerGroup.md)
