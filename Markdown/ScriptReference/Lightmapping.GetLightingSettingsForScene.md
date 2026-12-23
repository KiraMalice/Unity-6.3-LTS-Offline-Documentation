---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.GetLightingSettingsForScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.GetLightingSettingsForScene.html"
source_sha256: 71ad44351f2493526d3f9821bfa943794d853f83fa0a71fc347a3e24bac1e77c
---

# [Lightmapping](Lightmapping.md).GetLightingSettingsForScene

## Declaration

```csharp
public static LightingSettings GetLightingSettingsForScene(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The [Scene](SceneManagement.Scene.md) object. |

### Returns

**LightingSettings**
The [LightingSettings](LightingSettings.md) object if [Scene.isLoaded](SceneManagement.Scene-isLoaded.md) is `true`. Otherwise returns `null`.

### Description

Gets the [LightingSettings](LightingSettings.md) object of a [Scene](SceneManagement.Scene.md) object.

Additional resources: [Lightmapping.SetLightingSettingsForScene](Lightmapping.SetLightingSettingsForScene.md).
