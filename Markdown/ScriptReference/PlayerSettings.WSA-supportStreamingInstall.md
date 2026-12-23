---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA-supportStreamingInstall.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA-supportStreamingInstall.html"
source_sha256: e62e8e645ccb922c5e6ad156c9fe3ff2b68b2428c0b9b0a9746e170f7f4bf3fa
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).supportStreamingInstall

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool supportStreamingInstall;
```

### Description

Indicates whether you can launch the Universal Windows Platform application package before installation is complete.

In the Editor, Unity displays this under **Streaming Install** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md).   
If you enable Streaming Install, you must also set a [lastRequiredScene](PlayerSettings.WSA-lastRequiredScene.md) value to indicate which scenes the application requires to launch and which scenes are streamable.   
  
Unity generates an AppxContentGroupMap.xml file which specifies the assets that the application requires to launch and which the application can stream in the background while the application is running.   
The application requires the assets from the scenes from the top of [the Build list](../Manual/BuildSettings.md) through to the lastRequiredScene and does not launch until it installs these assets. The application considers assets from the remaining scenes as streamable which allows the application to launch before installing these assets..   
  
For information on Streaming install, see [Microsoft's documentation.](https://docs.microsoft.com/en-us/windows/msix/package/streaming-install)
