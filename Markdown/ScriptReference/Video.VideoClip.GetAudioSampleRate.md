---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoClip.GetAudioSampleRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoClip.GetAudioSampleRate.html"
source_sha256: 564d8dc3999e6fce9f00f7e936fc9876672b282caf25e773add4aae8656014ae
---

# [VideoClip](Video.VideoClip.md).GetAudioSampleRate

## Declaration

```csharp
public uint GetAudioSampleRate(ushort audioTrackIdx);
```

### Parameters

| Parameter | Description |
| --- | --- |
| audioTrackIdx | Index of the audio queried audio track. |

### Returns

**uint**
The sampling rate in hertz.

### Description

Get the audio track sampling rate in hertz (Hz).

The audio sampling rate is the number of times per second a sample of audio is captured. Higher sample rates usually result in more realistic sounds and better sound quality, but files are larger.
This is useful to know so that you can cater your audio to different devices. A VideoClip could have multiple audio tracks for different quality levels, which you can change depending on the device.  
  
Additional resources: [VideoPlayer.EnableAudioTrack](Video.VideoPlayer.EnableAudioTrack.md).

```csharp
using UnityEngine;
using UnityEngine.Video;

public class AudioSampleRateExample : MonoBehaviour
{
    VideoPlayer videoPlayer;

    void Start()
    {
        videoPlayer = GetComponent<VideoPlayer>();
        // Get the VideoClip from the VideoPlayer
        VideoClip clip = videoPlayer.clip;

        if (clip != null)
        {
            // Get the number of audio tracks in the VideoClip
            int audioTrackCount = clip.audioTrackCount;

            // Loop through each audio track and output their audio sample rate. 
            for (ushort i = 0; i < audioTrackCount; i++)
            {
                Debug.Log("Audio track " + i + " has the following audio sampling rate: " + clip.GetAudioSampleRate(i));
            }
        }
        else
        {
            Debug.LogError("No VideoClip assigned to the VideoPlayer.");
        }
    }
}
```
