---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-streamingMipmapsAddAllCameras.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-streamingMipmapsAddAllCameras.html"
source_sha256: f13f0e5160a0861dcd411225b1e051a24af57ebee8990cb40f86c9f09418fb3e
---

# [QualitySettings](QualitySettings.md).streamingMipmapsAddAllCameras

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static bool streamingMipmapsAddAllCameras;
```

### Description

Process all enabled Cameras for texture streaming (rather than just those with StreamingController components).

Set to True to process all enabled Cameras for texture streaming. This is a quick way to set up an existing project.
Set to False to process only those Cameras that have active StreamingController components. This allows more fine grain control.  
  
StreamingController components are always considered in the streaming system. These are considered active locations in the following cases:  
- Camera and StreamingController are enabled.  
- Camera is disabled but StreamingController is in a preloading state.  
Additional resources: [StreamingController](StreamingController.md).
