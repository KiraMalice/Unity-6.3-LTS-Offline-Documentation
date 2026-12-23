---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA-lastRequiredScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA-lastRequiredScene.html"
source_sha256: 1b11a3cb0a446c79b3637f75de96a5811749e01ccb5c956d4553f2da0f179dcb
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).lastRequiredScene

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int lastRequiredScene;
```

### Description

The scene index number from the [Scenes in Build](../Manual/BuildSettings.md) list for the last scene that must be present in a **Streaming Install** build.

In the Editor, Unity displays this under **Packaging** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md).   
For an application to start, Unity requires all scenes in the Build Settings, up to this index, to be present on the device. If your application requires every scene in the list before the application can start, set this value to the index of the last scene in the list (scene\_count - 1).   
A scene may only use assets from another scene with a *smaller* index value. This means that the ordering of scenes within a streaming install is important because it determines the order in which Unity installs. Your application can't share assets in scenes lower down the list (larger index value) with scenes higher in the list (smaller index value).  
  
**Note**: By default, Unity disables Streaming Install and ignores this value. Set [supportStreamingInstall](PlayerSettings.WSA-supportStreamingInstall.md) to `true` or check the **Streaming Install** option in PlayerSettings to enable this feature.
