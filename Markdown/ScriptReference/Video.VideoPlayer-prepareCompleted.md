---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-prepareCompleted.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-prepareCompleted.html"
source_sha256: 3aa39cd00ac14083480ba6d3db87d7ca26d58793bfac01ce8034f57c132bef77
---

# [VideoPlayer](Video.VideoPlayer.md).prepareCompleted

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The instance of the VideoPlayer that invoked the event. |

### Description

The [VideoPlayer](Video.VideoPlayer.md) invokes this event when the video is ready for playback.

The [VideoPlayer](Video.VideoPlayer.md) uses [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md) to ready a video for playback. When the preparation finishes, the [VideoPlayer](Video.VideoPlayer.md) invokes this callback. If you start playback after this callback is invoked, frames become available instantly.
If you call [VideoPlayer.Play](Video.VideoPlayer.Play.md) without using [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md) first, the [VideoPlayer](Video.VideoPlayer.md) invokes `Prepare()` anyway. If preparation succeeds, the [VideoPlayer](Video.VideoPlayer.md) still invokes this event.  
  
Additional resources: [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md), [EventHandler](Video.VideoPlayer.EventHandler.md).

```csharp
// In this script, you can only interact with the button to play the video after the VideoPlayer 
// finishes its preparation of the video. To start the preparation process, press Spacebar in Play mode. 

// Attach this script to the GameObject you want to play a video clip on. 
// Attach a VideoPlayer component with a video clip and assign a Button in the Inspector.

using UnityEngine;
using UnityEngine.UI;
using UnityEngine.Video;

public class PrepareExample: MonoBehaviour
{
    VideoPlayer videoPlayer;
    public Button playButton;

    private void Awake()
    {
        // Get the VideoPlayer component from GameObject with this script attached.  
        videoPlayer = GetComponent<VideoPlayer>();
        // Attach the event handler, which triggers when the VideoPlayer finishes its preparation. 
        videoPlayer.prepareCompleted += OnPrepareCompleted;
        videoPlayer.playOnAwake = false;
        playButton.interactable = false;
    }

    // Event handler for when VideoPlayer finishes the preparation process. 
    void OnPrepareCompleted(VideoPlayer vp)
    {
        Debug.Log("Preparation complete. You can now play the video.");
        
        // Preparation is complete so allow interactions with the play button. 
        playButton.interactable = true;
        playButton.onClick.AddListener(OnPlayButtonClicked);
    }

    void OnPlayButtonClicked()
    {
        // If the play button is clicked and the preparation is done, play the video. 
        if (videoPlayer.isPrepared)
        {
            videoPlayer.Play();
        }
    }

    private void Update()
    {
        // Press Spacebar to prepare the video. 
        if (Input.GetKeyDown("space"))
        {
            if (!videoPlayer.isPrepared)
            {
                videoPlayer.Prepare(); 
            }
        }
    }
}
```
