---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.MediaEncoder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.MediaEncoder.html"
source_sha256: 57118cd2c92194c815064aff4e952b2b2d449faf970153bf46c4f8634b3f8c29
---

# MediaEncoder

class in
UnityEditor.Media

## Declaration

```csharp

```

### Description

Encodes images and audio samples into an audio or movie file.

This class is available only in the Unity Editor and isn't included in Player builds.  
  
Constructing an instance of this class creates an encoder that will create an audio, video or audio/video file with the specified tracks in it.  
  
Call the AddFrame() and AddSamples() methods alternately for each track, so that frames and samples keep each track equally filled.  
  
Once all the wanted frames and samples are added to the file, call Dispose() to end each track properly and close the file.

```csharp
using UnityEditor.Media;
using UnityEngine;
using Unity.Collections;
using System.IO;

public class Recorder
{
    static public void RecordMovie()
    {
        var videoAttr = new VideoTrackAttributes
        {
            frameRate = new MediaRational(50),
            width = 320,
            height = 200,
            includeAlpha = false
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

### Constructors

| Constructor | Description |
| --- | --- |
| [MediaEncoder](Media.MediaEncoder-ctor.md) | Create a new encoder with various track arrangements. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddFrame](Media.MediaEncoder.AddFrame.md) | Appends a frame to the file's video track. |
| [AddSamples](Media.MediaEncoder.AddSamples.md) | Appends sample frames to the specified audio track. |
| [Dispose](Media.MediaEncoder.Dispose.md) | Finishes writing all tracks and closes the file being written. |
