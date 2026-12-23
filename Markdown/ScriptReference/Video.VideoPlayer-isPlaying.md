---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-isPlaying.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-isPlaying.html"
source_sha256: 4d9d1479c240d0c06853ee9d35a143c58aee1bee41d3867f31955a31487927dd
---

# [VideoPlayer](Video.VideoPlayer.md).isPlaying

## Declaration

```csharp
public bool isPlaying;
```

### Description

Returns whether the VideoPlayer is currently playing the content.

This variable returns `false` if the video is paused. If you call [VideoPlayer.Play](Video.VideoPlayer.Play.md), it might not always set `isPlaying` to `true`. The [VideoPlayer](Video.VideoPlayer.md) must successfully prepare the content before it starts to play. To prepare the content before you use [VideoPlayer.Play](Video.VideoPlayer.Play.md), use [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).  
  
Additional resources: [VideoPlayer.Play](Video.VideoPlayer.Play.md), [VideoPlayer.isPaused](Video.VideoPlayer-isPaused.md), [VideoPlayer.Pause](Video.VideoPlayer.Pause.md).

```csharp
// In the Inspector of a GameObject, attach this script and a VideoPlayer component. 

using UnityEngine;
using UnityEngine.Video;

public class IsPlayingExample: MonoBehaviour
{
    VideoPlayer videoPlayer; 

    void Start()
    {
        // Get the VideoPlayer component from the GameObject with this script attached. 
        videoPlayer = GetComponent<VideoPlayer>();
    }

    private void Update()
    {
        // Press the Spacebar to pause the video if it's playing. 
        if (Input.GetKeyDown("space"))
        {
            // If the VideoPlayer is currently playing a video, pause the video. 
            if(videoPlayer.isPlaying)
            {
                videoPlayer.Pause(); 
            }
        }
    }
}
```
