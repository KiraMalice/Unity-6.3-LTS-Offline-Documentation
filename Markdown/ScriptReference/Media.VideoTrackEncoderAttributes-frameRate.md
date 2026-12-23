---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.VideoTrackEncoderAttributes-frameRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.VideoTrackEncoderAttributes-frameRate.html"
source_sha256: d1bfb6ee5cedab3e392625bcf2632b2d01dbc26ef345ca940def77deba42b248
---

# [VideoTrackEncoderAttributes](Media.VideoTrackEncoderAttributes.md).frameRate

## Declaration

```csharp
public Media.MediaRational frameRate;
```

### Description

The frame rate for the encoded video, in frames per second, expressed as a fraction.

To indicate that the track uses a variable frame rate (VFR), specify a frame rate of 0, or an invalid frame rate. In VFR mode, there is no pre-defined frame duration, which means that frames that you add using [MediaEncoder.AddFrame](Media.MediaEncoder.AddFrame.md) must use the overload that receives a [MediaTime](Media.MediaTime.md).
