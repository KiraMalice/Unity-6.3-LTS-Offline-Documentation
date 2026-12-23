---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-PresetManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-PresetManager.html"
source_sha256: 319e5a9c8435f6a298fc2488a8fc0d83e15211c8f8637aa7d3a4d3797b20358a
---

# Preset Manager project settings reference

Use the Preset Manager project settings (menu: **Edit** > **Project Settings** > **Preset Manager**) to manage custom [presets](Presets.md) which specify the default properties when you add a component to a GameObject or a new asset to your project. The default presets you define override Unity’s default settings.

For more information on using the Preset Manager project settings window, refer to [Set default preset assets](presets-default.md).

## Preset Manager reference

![Preset Manager window](../../uploads/Main/preset-reference.png)


Preset Manager window

| **Property** | **Description** |
| --- | --- |
| **Filter** | Defines which components or importers the preset is applied to. For more information, refer to [Filter default preset assets](presets-default.md#filter-default-preset-assets). |
| **Preset** | Sets the preset you want to use. By default, a preset applies to all components or asset importers of that preset type once you create it. If you want to only apply it to specific components or asset types, use the **Filter** field to define when to apply the preset. |
| **Add Default Preset** | Choose the **Importer**, **Component**, or **ScriptableObject** to add a preset to. |

## Additional resources

- [Create preset assets](presets-creating-using.md)
- [Apply preset assets](presets-apply.md)
- [Set default preset assets](presets-default.md)
