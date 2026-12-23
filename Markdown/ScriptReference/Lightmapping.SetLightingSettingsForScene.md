---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.SetLightingSettingsForScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.SetLightingSettingsForScene.html"
source_sha256: eb83df1dbce0d9872359f11c27642dc2a22f05991a517212f055693b476cb251
---

# [Lightmapping](Lightmapping.md).SetLightingSettingsForScene

## Declaration

```csharp
public static void SetLightingSettingsForScene(SceneManagement.Scene scene,
LightingSettings lightingSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The [Scene](SceneManagement.Scene.md) object. If the [Scene.isLoaded](SceneManagement.Scene-isLoaded.md) property is `false`, the method does not apply the settings. |
| lightingSettings | The [LightingSettings](LightingSettings.md) object. |

### Description

Applies the settings specified in the [LightingSettings](LightingSettings.md) object to the [Scene](SceneManagement.Scene.md) object.

Additional resources: [Lightmapping.SetLightingSettingsForScenes](Lightmapping.SetLightingSettingsForScenes.md), [Lightmapping.GetLightingSettingsForScene](Lightmapping.GetLightingSettingsForScene.md).
