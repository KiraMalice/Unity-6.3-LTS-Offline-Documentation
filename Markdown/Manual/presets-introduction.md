---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/presets-introduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/presets-introduction.html"
source_sha256: 3f3b38d674ab3167e4819887a7dc72de69ff412994da327076925bf484322b8e
---

# Introduction to preset assets

Use preset assets to save and reuse configurations of components, assets, and Project Settings and then apply that configuration in other instances of the same context. Presets help you avoid having to manually configure the same settings repeatedly.

For example, you can edit the properties of a Rigidbody component, save these settings to a preset asset, then apply that preset asset to Rigidbody components in other GameObjects. The preset applies only to the Rigidbody component and doesn’t affect other components.

You can store presets in the `Assets` folder of your project. Use the [Project](ProjectView.md) window to view and select presets to edit in the **Inspector**.

![Example of Preset assets in the Project window, organized in a Presets subfolder](../../uploads/Main/preset-assets.png)


Example of Preset assets in the Project window, organized in a Presets subfolder

For information on creating preset assets, refer to [Create preset assets](presets-creating-using.md).

## Default presets

Instead of applying presets on an individual GameObject or component level, you can use the [Preset Manager project settings window](presets-default.md) to apply presets by default to any new component you create or asset you import. You can also programatically apply default presets based on an asset’s location in a folder structure. For more information, refer to [Apply default presets to assets by folder](DefaultPresetsByFolder.md).

## Additional resources

- [Create preset assets](presets-creating-using.md)
- [Apply preset assets](presets-apply.md)
- [Set default preset assets](presets-default.md)
