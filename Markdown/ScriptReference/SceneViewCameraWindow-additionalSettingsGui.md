---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneViewCameraWindow-additionalSettingsGui.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneViewCameraWindow-additionalSettingsGui.html"
source_sha256: 445a853262ef7e6cd181d2ffe1978444b7c22f43a0b92e08f6a4f8b3584c527a
---

# [SceneViewCameraWindow](SceneViewCameraWindow.md).additionalSettingsGui

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The [SceneView](SceneView.md) that opened the [SceneViewCameraWindow](SceneViewCameraWindow.md) window. |

### Description

Subscribe to this event to receive a callback when the [SceneViewCameraWindow.OnGUI](SceneViewCameraWindow.OnGUI.md) function is called.

```csharp
using UnityEditor;
using UnityEngine;

[InitializeOnLoad]
static class AdditionalCameraSettings
{
    static AdditionalCameraSettings()
    {
        SceneViewCameraWindow.additionalSettingsGui += DoAdditionalCameraSettings;
    }

    static void DoAdditionalCameraSettings(SceneView sceneView)
    {
        GUILayout.Label("Additional Settings", EditorStyles.boldLabel);

        float easing = sceneView.cameraSettings.easingDuration;

        EditorGUI.BeginChangeCheck();

        easing = EditorGUILayout.Slider("Easing Duration", easing, 0.001f, 1f);

        if (EditorGUI.EndChangeCheck())
            sceneView.cameraSettings.easingDuration = easing;
    }
}
```
