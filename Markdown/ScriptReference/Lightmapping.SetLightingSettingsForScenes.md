---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.SetLightingSettingsForScenes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.SetLightingSettingsForScenes.html"
source_sha256: eb6104028bfb7fb4b51fffd50dc6ae871cd49de5c9c8f5929ced4e67556bf948
---

# [Lightmapping](Lightmapping.md).SetLightingSettingsForScenes

## Declaration

```csharp
public static void SetLightingSettingsForScenes(Scene[] scenes,
LightingSettings lightingSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scenes | The array of [Scene](SceneManagement.Scene.md) objects. If the [Scene.isLoaded](SceneManagement.Scene-isLoaded.md) property is `false` on a Scene object, the method does not apply the settings to that object. |
| lightingSettings | The [LightingSettings](LightingSettings.md) object. |

### Description

Applies the settings specified in the [LightingSettings](LightingSettings.md) object to an array of [Scene](SceneManagement.Scene.md) objects.

Additional resources: [Lightmapping.SetLightingSettingsForScene](Lightmapping.SetLightingSettingsForScene.md), [Lightmapping.GetLightingSettingsForScene](Lightmapping.GetLightingSettingsForScene.md).
