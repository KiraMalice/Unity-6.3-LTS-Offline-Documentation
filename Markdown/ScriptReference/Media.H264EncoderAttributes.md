---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.H264EncoderAttributes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.H264EncoderAttributes.html"
source_sha256: 0830b0a96b2f9dc5bcc0119f87962f284e212de5bd070f055b274217978a5e2a
---

# H264EncoderAttributes

struct in
UnityEditor.Media

## Declaration

```csharp

```

### Description

Descriptor for H.264 encoder attributes.

```csharp
using UnityEditor.Media;
using UnityEngine;
using UnityEditor;
using Unity.Collections;
using System.IO;

public class Recorder
{
    static public void RecordMovie()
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

        var audioAttr = new AudioTrackAttributes
        {
            sampleRate = new MediaRational(48000),
            channelCount = 2,
            language = "fr"
        };

        int sampleFramesPerVideoFrame = audioAttr.channelCount *
            audioAttr.sampleRate.numerator / videoAttr.frameRate.numerator;

        var encodedFilePath = Path.Combine(Path.GetTempPath(), "my_movie.mp4");

        Texture2D tex = new Texture2D((int)videoAttr.width, (int)videoAttr.height, TextureFormat.RGBA32, false);

        using (var encoder = new MediaEncoder(encodedFilePath, videoAttr, audioAttr))
        using (var audioBuffer = new NativeArray<float>(sampleFramesPerVideoFrame, Allocator.Temp))
        {
            for (int i = 0; i < 100; ++i)
            {
                // Fill 'tex' with the video content to be encoded into the file for this frame.
                // ...
                encoder.AddFrame(tex);

                // Fill 'audioBuffer' with the audio content to be encoded into the file for this frame.
                // ...
                encoder.AddSamples(audioBuffer);
            }
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [gopSize](Media.H264EncoderAttributes-gopSize.md) | The maximum size of a group of pictures, in frames. |
| [numConsecutiveBFrames](Media.H264EncoderAttributes-numConsecutiveBFrames.md) | The maximum number of consecutive B frames between I and P frames. |
| [profile](Media.H264EncoderAttributes-profile.md) | The VideoEncodingProfile for the encoded video. |
