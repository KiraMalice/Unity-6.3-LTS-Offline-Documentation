---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-loopPointReached.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-loopPointReached.html"
source_sha256: 189d30648238e477e2e15cd73020dae00245deceb0ab6fa452f46d5dcf61da6d
---

# [VideoPlayer](Video.VideoPlayer.md).loopPointReached

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The instance of the VideoPlayer that invokes the event. |

### Description

The VideoPlayer emits this event when the video reaches the end of its playback.

If you set the [VideoPlayer.isLooping](Video.VideoPlayer-isLooping.md) property to `true`, this event makes the video play again. Otherwise the [VideoPlayer](Video.VideoPlayer.md) stops. You can also set the **Loop** property in the Inspector window of the [VideoPlayer](Video.VideoPlayer.md) component.  
  
Additional resources: [VideoPlayer.isLooping](Video.VideoPlayer-isLooping.md), [VideoPlayer.started](Video.VideoPlayer-started.md), [EventHandler](Video.VideoPlayer.EventHandler.md).

```csharp
// This script plays a Particle System when the video finishes, and then loops the video. 
// Attach this script and a VideoPlayer component to a GameObject. Also attach a ParticleSystem in the Inspector. 

using UnityEngine;
using UnityEngine.Video;

public class LoopPointReachedExample : MonoBehaviour
{
    VideoPlayer videoPlayer;
    public ParticleSystem particles; 

    void Start()
    {
        videoPlayer = GetComponent<VideoPlayer>();
        particles.playOnAwake = false; 

        // When the video playback is done, restart the video. 
        videoPlayer.isLooping = true;

        // Each time the video reaches the end, call this function. 
        videoPlayer.loopPointReached += OnLoopPointReached;

        videoPlayer.Play();
    }

    void OnLoopPointReached(VideoPlayer vp)
    {
        // Play the particle effect when the video reaches the end.  
        Debug.Log("Loop finished, play particle effect.");
        particles.Play();
    }
}
```
