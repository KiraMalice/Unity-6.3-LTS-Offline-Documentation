---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioRenderer.GetSampleCountForCaptureFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioRenderer.GetSampleCountForCaptureFrame.html"
source_sha256: 6a8fcba613fed79b1224f0cf12b7ee74a0d28b29ec52e369d0c4ba2f19ef9ac7
---

# [AudioRenderer](AudioRenderer.md).GetSampleCountForCaptureFrame

## Declaration

```csharp
public static int GetSampleCountForCaptureFrame();
```

### Returns

**int**
Number of sample frames available since the last recorded frame, or 0 if the engine isn't in recording mode.

### Description

Returns the number of sample frames available since the last time [AudioRenderer.Render](AudioRenderer.Render.md) was called. This count depends on the frame capture rate.

A sample frame holds one sample for each output channel. Multiply this count by the channel count of the current speaker mode to get the length of the buffer that [AudioRenderer.Render](AudioRenderer.Render.md) fills.  
  
The count follows [Time.captureDeltaTime](Time-captureDeltaTime.md) when that property is non-zero, and [Time.deltaTime](Time-deltaTime.md) otherwise.  
  
Call [AudioRenderer.Render](AudioRenderer.Render.md) on every frame, including the frames that report 0. Unity discards the audio for any frame you skip, and only [AudioRenderer.Render](AudioRenderer.Render.md) carries the leftover samples forward to the next frame.

```csharp
using Unity.Collections;
using UnityEngine;

public class SampleCountExample : MonoBehaviour
{
    void Update()
    {
        // Assumes AudioRenderer.Start has already been called.
        int sampleFrames = AudioRenderer.GetSampleCountForCaptureFrame();

        AudioConfiguration config = AudioSettings.GetConfiguration();
        AudioSpeakerMode speakerMode = config.speakerMode;
        int channels = speakerMode.ChannelCount();

        NativeArray<float> buffer = new NativeArray<float>(
            sampleFrames * channels, Allocator.Temp);

        // Render runs even when the count is zero, so that the next
        // frame reports the samples accumulated so far.
        AudioRenderer.Render(buffer);
        buffer.Dispose();
    }
}
```
