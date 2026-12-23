---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-time.html"
source_sha256: 319d7b4ea618706b94e1cf1be10523bc5739ace9406ec6a24de3da8dc0af8dad
---

# [VideoPlayer](Video.VideoPlayer.md).time

## Declaration

```csharp
public double time;
```

### Description

The presentation time of the currently available frame in [VideoPlayer.texture](Video.VideoPlayer-texture.md) in seconds.

Use `VideoPlayer.time` to achieve the following actions:

- Start the video at a certain time.
- Search through a video.
- Synchronize a part of your clip with another element- for example, with sounds, visual effects or events.

When you set `VideoPlayer.time`, it initiates a seek operation. For example, if you set `VideoPlayer.time = 10` , the VideoPlayer:

1. Starts to move the video towards the 10 second mark.
2. Fires the [VideoPlayer.seekCompleted](Video.VideoPlayer-seekCompleted.md) event when it reaches 10 seconds.
3. Prepares the frame at this time for display.
4. Triggers [VideoPlayer.frameReady](Video.VideoPlayer-frameReady.md) when the frame is prepared and displays the frame.

The `time` value only properly settles when the VideoPlayer displays the frame.  
  
If you set `time` to another value during this operation, the VideoPlayer creates a new seek operation and adds it to a queue. The new operation will start when the previous one completes.  
  
Additional resources: [VideoPlayer.Play](Video.VideoPlayer.Play.md), [VideoPlayer.texture](Video.VideoPlayer-texture.md).

```csharp
using UnityEngine; 
using UnityEngine.Video; 

public class TimeExample : MonoBehaviour
{
    VideoPlayer videoPlayer;

    private void Start()
    {
        // Get the VideoPlayer component from the GameObject that contains this script.  
        videoPlayer = GetComponent<VideoPlayer>();
        // Skip to 10 seconds into the video. 
        videoPlayer.time = 10.0f;
        // Play the video. 
        videoPlayer.Play();
    }
}
```
