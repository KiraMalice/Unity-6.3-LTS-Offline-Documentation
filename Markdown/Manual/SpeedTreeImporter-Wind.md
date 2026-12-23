---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SpeedTreeImporter-Wind.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SpeedTreeImporter-Wind.html"
source_sha256: 325b501000aa04df7eacdfb243ba15651984fa4aaa736fa6225d87e67d50d871
---

# Wind tab

Use the **Wind** tab to adjust the wind settings for imported SpeedTree 9 assets with the .st9 file type.

To change wind settings for .st or .spm files, use the [Wind section in the SpeedTree Model tab](SpeedTreeImporter-Model.md#wind).

To change model or materials settings, use the [Model tab](SpeedTreeImporter-Model.md) or [Materials tab](SpeedTreeImporter-Materials.md).

![SpeedTree Importer Wind tab](../../uploads/Main/class-SpeedTreeImporter-Wind.png)


SpeedTree Importer Wind tab

| **Property** | **Description** |
| --- | --- |
| **Enable Wind** | Enable the wind animation configured in the [SpeedTree Modeler](https://docs.unity3d.com/speedtree-modeler/manual/). |
| **Strength Response** | Adjust how quickly the model responds to changes in wind strength. This property is available only when wind is enabled. |
| **Direction Response** | Adjust how quickly the model responds to changes in wind direction. This property is available only when wind is enabled. |
| **Randomness** | Adjust the amount of noise applied to the model’s motion. Higher values mean the model moves more independently from neighboring trees. |
