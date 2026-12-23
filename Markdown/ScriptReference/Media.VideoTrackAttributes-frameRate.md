---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.VideoTrackAttributes-frameRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.VideoTrackAttributes-frameRate.html"
source_sha256: 37c3b0e18997e3e6779dee50e64b08768423c19dfd09eb7d96f1e28a9c84f19e
---

# [VideoTrackAttributes](Media.VideoTrackAttributes.md).frameRate

## Declaration

```csharp
public Media.MediaRational frameRate;
```

### Description

Frames per second.

Expressed as a fraction so that rates such as 29.97 (precisely 30000/1001) are represented accurately.  
  
**Note**  
  
Specifying a 0 or invalid rate (see [MediaRational.isValid](Media.MediaRational-isValid.md)) indicates the video track uses Variable Frame Rate (VFR). In this mode of operation, because there is no pre-defined frame duration, all frames added through [MediaEncoder.AddFrame](Media.MediaEncoder.AddFrame.md) must use the overload that receives a [MediaTime](Media.MediaTime.md).
