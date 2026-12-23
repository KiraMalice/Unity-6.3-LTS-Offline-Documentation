---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoTimeReference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoTimeReference.html"
source_sha256: 7f951561d4a3870bb1549ef6bd191d194eaa9ac2f48fe368f13cae3525ae6ced
---

# VideoTimeReference

enumeration

## Declaration

```csharp

```

### Description

The clock that the [VideoPlayer](Video.VideoPlayer.md) observes to detect and correct drift.

Use these settings to control how the playback time of the video is synchronized with time sources.

```csharp
// This script changes the video playback speed based on a custom timer. 
// Attach this script and a VideoPlayer component to a GameObject in your Scene. 
// Assign a video clip to the VideoPlayer. 

using UnityEngine;
using UnityEngine.Video;

public class VideoTimeReferenceExample : MonoBehaviour
{
    VideoPlayer videoPlayer; 
    float customExternalTime = 0.0f;
    float timeSlider = 1.0f;

    private void OnGUI()
    {
        // Create a slider you can use to change the playback speed. 
        GUI.Label(new Rect(0, 0, 300, 300),$"Time scale : {timeSlider}");
        timeSlider = GUI.HorizontalSlider(new Rect(0, 30, 300, 300), timeSlider, 1.0f, 3.0f);
    }

    void Start()
    {
        videoPlayer = GetComponent<VideoPlayer>();
        if (!videoPlayer)
        {
            Debug.LogError("VideoPlayer not assigned!");
            return;
        }

        // Set default time reference to External time. 
        videoPlayer.timeReference = VideoTimeReference.ExternalTime;
        videoPlayer.Play();
    }

    void Update()
    {
        // Increment custom time manually. 
        customExternalTime += timeSlider * Time.deltaTime;
        videoPlayer.externalReferenceTime = customExternalTime;
    }

}
```

### Properties

| Property | Description |
| --- | --- |
| [Freerun](Video.VideoTimeReference.Freerun.md) | The video plays without influence from external time sources. |
| [InternalTime](Video.VideoTimeReference.InternalTime.md) | The internal reference clock the VideoPlayer observes to detect and correct drift. |
| [ExternalTime](Video.VideoTimeReference.ExternalTime.md) | The external reference clock the VideoPlayer observes to detect and correct drift. |
