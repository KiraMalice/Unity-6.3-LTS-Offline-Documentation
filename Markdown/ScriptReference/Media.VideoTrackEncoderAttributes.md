---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.VideoTrackEncoderAttributes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.VideoTrackEncoderAttributes.html"
source_sha256: c3c9fb5e255c56d8537d3151959df3106e60fa653f3043c2c0cc625dba82deb5
---

# VideoTrackEncoderAttributes

struct in
UnityEditor.Media

## Declaration

```csharp

```

### Description

Descriptor for video track format.

```csharp
using UnityEditor.Media;
using UnityEditor;
using UnityEngine;

public class Recorder
{
    public VideoTrackEncoderAttributes CreateEncoderAttributes()
    {
        H264EncoderAttributes h264Attr = new H264EncoderAttributes
        {
            gopSize = 25,
            numConsecutiveBFrames = 2,
            profile = VideoEncodingProfile.H264High
        };

        var videoAttr = new VideoTrackEncoderAttributes(h264Attr)
        {
            frameRate = new MediaRational(50),
            width = 320,
            height = 200,
            targetBitRate = 3000000
        };

        return videoAttr;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [bitRateMode](Media.VideoTrackEncoderAttributes-bitRateMode.md) | The VideoBitrateMode for the encoded video. |
| [frameRate](Media.VideoTrackEncoderAttributes-frameRate.md) | The frame rate for the encoded video, in frames per second, expressed as a fraction. |
| [height](Media.VideoTrackEncoderAttributes-height.md) | The image height in pixels. |
| [includeAlpha](Media.VideoTrackEncoderAttributes-includeAlpha.md) | True if the track is to include the alpha channel found in the texture passed to AddFrame. False otherwise. |
| [targetBitRate](Media.VideoTrackEncoderAttributes-targetBitRate.md) | The target bit rate for the encoder. |
| [width](Media.VideoTrackEncoderAttributes-width.md) | The image width in pixels. |

### Constructors

| Constructor | Description |
| --- | --- |
| [VideoTrackEncoderAttributes](Media.VideoTrackEncoderAttributes-ctor.md) | Create a new VideoTrackEncoderAttributes with specific H.264 encoding options. |
