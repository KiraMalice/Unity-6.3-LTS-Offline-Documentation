---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.Play.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.Play.html"
source_sha256: a8864528d3755620feab6198004ca24b854ded08bbad375c29dde2211ec2b0dd
---

# [VideoPlayer](Video.VideoPlayer.md).Play

## Declaration

```csharp
public void Play();
```

### Description

Starts or resumes the playback of a video.

If the video isn't prepared, this method will prepare the video before it starts playback, but playback won't be instant. To make playback instant, use [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md) and wait for preparation to finish (when [VideoPlayer.prepareCompleted](Video.VideoPlayer-prepareCompleted.md) fires), before you use this method.  
  
If you use [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md) and then play the video before preparation finishes, the VideoPlayer will finish preparation and then play the video.   
  
Additional resources: [VideoPlayer.isPlaying](Video.VideoPlayer-isPlaying.md), [VideoPlayer.Pause](Video.VideoPlayer.Pause.md), [VideoPlayer.started](Video.VideoPlayer-started.md).

```csharp
using UnityEngine;
using UnityEngine.Video;

public class PlayExample : MonoBehaviour
{
    void Start()
    {
        // Get the VideoPlayer attached to this GameObject.
        // You need to attach a VideoPlayer component in the Inspector for this script to work. 
        var videoPlayer = GetComponent<VideoPlayer>();

        videoPlayer.Play();

    }
}
```
