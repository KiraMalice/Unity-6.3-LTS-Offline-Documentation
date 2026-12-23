---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.Pause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.Pause.html"
source_sha256: 2616626b9829f65934324655b77fd8dc00c9f6aa2833923be3466ddedbbff8ef
---

# [VideoPlayer](Video.VideoPlayer.md).Pause

## Declaration

```csharp
public void Pause();
```

### Description

Pauses the playback and leaves the current time intact.

Use this method to pause the playback of a video. This method sets [VideoPlayer.isPlaying](Video.VideoPlayer-isPlaying.md) to `false`. To play again, use [VideoPlayer.Play](Video.VideoPlayer.Play.md).   
  
If you pause the video when the VideoPlayer isn't prepared, this method triggers preparation and shows the first frame of the video.   
  
If you seek through to a different point in the video and then call `Pause()` before the VideoPlayer finishes preparation, it triggers preparation and shows the frame that was the seek target. For example, if you set [VideoPlayer.time](Video.VideoPlayer-time.md) to `10.0f` and then call `Pause()`, it shows the frame at 10 seconds.  
  
Additional resources: [VideoPlayer.Play](Video.VideoPlayer.Play.md).

```csharp
// In the Inspector of a GameObject, attach this script and a VideoPlayer component. 

using UnityEngine;
using UnityEngine.Video;

public class PauseExample: MonoBehaviour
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
            if (videoPlayer.isPlaying)
            {
                videoPlayer.Pause(); 
            }
        }
    }
}
```
