---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.FSR2CommandInitializationData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.FSR2CommandInitializationData.html"
source_sha256: 8ce0cc7013b5c9d5cbae717ae878ff82c22d950b2489f3eef4bfba2440040df1
---

# FSR2CommandInitializationData

struct in
UnityEngine.AMD

/

Implemented in:[UnityEngine.AMDModule](UnityEngine.AMDModule.md)

## Declaration

```csharp

```

### Description

Represents the initialization state of a [FSR2Context](AMD.FSR2Context.md). You can only use and set this when calling [GraphicsDevice.CreateFeature](AMD.GraphicsDevice.CreateFeature.md).

### Properties

| Property | Description |
| --- | --- |
| [displaySizeHeight](AMD.FSR2CommandInitializationData-displaySizeHeight.md) | The height of the presentation resolution targeted by the upscaling process. |
| [displaySizeWidth](AMD.FSR2CommandInitializationData-displaySizeWidth.md) | The width of the presentation resolution targeted by the upscaling process. |
| [ffxFsrFlags](AMD.FSR2CommandInitializationData-ffxFsrFlags.md) | Initialization flags. Additional resources: FfxFsr2InitializationFlags. |
| [maxRenderSizeHeight](AMD.FSR2CommandInitializationData-maxRenderSizeHeight.md) | The maximum height that rendering will be performed at. |
| [maxRenderSizeWidth](AMD.FSR2CommandInitializationData-maxRenderSizeWidth.md) | The maximum width that rendering will be performed at. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetFlag](AMD.FSR2CommandInitializationData.GetFlag.md) | Helper function. Identifies whether an initialization flag is set or unset. See Also: FfxFsr2InitializationFlags. |
| [SetFlag](AMD.FSR2CommandInitializationData.SetFlag.md) | Helper function. Controls the initialization feature flags set. See Also: FfxFsr2InitializationFlags. |
