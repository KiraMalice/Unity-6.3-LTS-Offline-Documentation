---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioRenderer.Render.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioRenderer.Render.html"
source_sha256: 7380e19850db7121b0aae0a8f1471966f21228c43c01de8a1101f1e18389c09d
---

# [AudioRenderer](AudioRenderer.md).Render

## Declaration

```csharp
public static bool Render(NativeArray<float> buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buffer | The buffer to write the sample data to. Its length must be the value that [AudioRenderer.GetSampleCountForCaptureFrame](AudioRenderer.GetSampleCountForCaptureFrame.md) returns, multiplied by the channel count of the current speaker mode. |

### Returns

**bool**
Returns `true` if the recording succeeded and `false` if the engine isn't in recording mode.

### Description

Writes the audio rendered since the previous call into the supplied buffer.

Call this method once per frame while the engine is in recording mode. Unity writes interleaved samples for every output channel into the buffer, so the buffer length must match the sample frame count that [AudioRenderer.GetSampleCountForCaptureFrame](AudioRenderer.GetSampleCountForCaptureFrame.md) reports, multiplied by the channel count of the current speaker mode.  
  
An oversized buffer takes audio from ahead of the current frame, so the recording drifts out of sync with the visuals.  
  
Call this method on every frame, including the frames where [AudioRenderer.GetSampleCountForCaptureFrame](AudioRenderer.GetSampleCountForCaptureFrame.md) returns 0, otherwise the capture stops producing samples. Pass a zero-length buffer on those frames. Calling this method outside recording mode logs an error and returns false.

```csharp
using Unity.Collections;
using UnityEngine;

public class RenderExample : MonoBehaviour
{
    void Update()
    {
        // Assumes AudioRenderer.Start has already been called.
        int sampleFrames = AudioRenderer.GetSampleCountForCaptureFrame();
        AudioConfiguration config = AudioSettings.GetConfiguration();
        AudioSpeakerMode speakerMode = config.speakerMode;
        int channels = speakerMode.ChannelCount();

        int length = sampleFrames * channels;
        NativeArray<float> buffer = new NativeArray<float>(
            length, Allocator.Temp);

        // A zero-length buffer is expected on frames that produce
        // fewer samples than one DSP buffer.
        if (AudioRenderer.Render(buffer) && sampleFrames > 0)
            Debug.Log("Rendered " + sampleFrames + " sample frames.");

        buffer.Dispose();
    }
}
```
