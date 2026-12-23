---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.EventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.EventHandler.html"
source_sha256: e6588db37a3d059ccde1d41439fb346e6c68d5ff77aa8c5aafd1f1f3700474eb
---

# [VideoPlayer](Video.VideoPlayer.md).EventHandler

## Declaration

```csharp
public delegate void EventHandler(Video.VideoPlayer source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The [VideoPlayer](Video.VideoPlayer.md) that emits the event. |

### Description

Delegate type for all events without parameters emitted by [VideoPlayer](Video.VideoPlayer.md)s.

Use this EventHandler to define what you want to happen when the [VideoPlayer](Video.VideoPlayer.md) emits certain events. This EventHandler accepts the following VideoPlayer events:

- [VideoPlayer.loopPointReached](Video.VideoPlayer-loopPointReached.md)
- [VideoPlayer.started](Video.VideoPlayer-started.md)
- [VideoPlayer.prepareCompleted](Video.VideoPlayer-prepareCompleted.md)
- [VideoPlayer.seekCompleted](Video.VideoPlayer-seekCompleted.md)

This EventHandler doesn't accept events that have parameters.   
  
Additional resources: For EventHandlers that can accept parameters, refer to VideoPlayer.ErrorEventHandler which handles [VideoPlayer.errorReceived](Video.VideoPlayer-errorReceived.md), VideoPlayer.FrameReadyEventHandler which handles [VideoPlayer.frameReady](Video.VideoPlayer-frameReady.md), and VideoPlayer.TimeEventHandler.

```csharp
// This script sets up a generic EventHandler to process a few different parameter-less events from the VideoPlayer. 

using UnityEngine;
using UnityEngine.Video;

public class EventHandlerExample : MonoBehaviour
{
    public VideoPlayer videoPlayer;


    void Start()
    {
        videoPlayer = GetComponent<VideoPlayer>();

        // Define a generic EventHandler for events that have the same signature.
        VideoPlayer.EventHandler eventHandler = OnVideoPlayerEvent;

        // Assign the generic EventHandler to manage multiple VideoPlayer events. 
        videoPlayer.prepareCompleted += eventHandler;
        videoPlayer.started += eventHandler;
        videoPlayer.loopPointReached += eventHandler;
        videoPlayer.seekCompleted += eventHandler;

        videoPlayer.Prepare();
    }

    // All those events will invoke this same function and be handled the same way. 
    private void OnVideoPlayerEvent(VideoPlayer vp)
    {
        Debug.Log("An event occurred on VideoPlayer.");
    }
}
```
