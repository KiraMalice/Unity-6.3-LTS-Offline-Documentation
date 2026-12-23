---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA.SetVisualAssetsImage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA.SetVisualAssetsImage.html"
source_sha256: aeebcf00b3aed00c937e37b152d467c5a1b079002abfa6cb294e0cd0b003107f
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).SetVisualAssetsImage

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetVisualAssetsImage(string image,
PlayerSettings.WSAImageType type,
PlayerSettings.WSAImageScale scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| image | Asset path for the image to use as the specified Logo. |
| type | [UWP Logo type](PlayerSettings.WSAImageType.md) to assign an image for. |
| scale | [UWP Scale type](PlayerSettings.WSAImageScale.md) to assign an image for. |

### Description

Sets the image to use as the Universal Windows Platform package logo.

In the Editor, Unity displays this under **Tile section** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md).  
**Important:** Unity writes these settings to the package manifest when it builds Universal Windows Platform for the first time. Building into an existing Universal Windows Platform build folder does not update the package manifest and does not apply any changes.
