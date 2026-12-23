---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-isPrepared.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-isPrepared.html"
source_sha256: 20fb3340939027780a50231675d6b45e57f34d067033c96ba63d95b52f71fc76
---

# [VideoPlayer](Video.VideoPlayer.md).isPrepared

## Declaration

```csharp
public bool isPrepared;
```

### Description

Returns whether the [VideoPlayer](Video.VideoPlayer.md) has successfully prepared the content to be played.

A prepared VideoPlayer can play back the content instantly because preliminary parsing and buffering has been done.  
  
A VideoPlayer starts out as not prepared (`false`). To prepare the VideoPlayer, you need to use [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md). When preparation is done, the VideoPlayer emits the [VideoPlayer.prepareCompleted](Video.VideoPlayer-prepareCompleted.md) event, which sets `isPrepared` to `true`.   
  
The property goes back to `false` when you or the VideoPlayer calls [VideoPlayer.Stop](Video.VideoPlayer.Stop.md).  
  
If there are preparation failures, this property might never be set to `true`. In this case, Unity sends an error description through the [VideoPlayer.errorReceived](Video.VideoPlayer-errorReceived.md) event.  
  
Additional resources: [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).

```csharp
using UnityEngine;
using UnityEngine.Video;
using System.Collections;

// In the Inspector of your GameObject, attach this script and a VideoPlayer component. 
// Also, assign a VideoClip to your VideoPlayer component.  
// Use this script to prepare a video.  

public class IsPreparedExample : MonoBehaviour
{
    public IEnumerator Start()
    {
        VideoPlayer videoPlayer = GetComponent<VideoPlayer>();
        videoPlayer.Prepare();
        // Loops until the video is ready.
        // Then outputs the message to the console when the preparation is done. 
        while (!videoPlayer.isPrepared)
        {
            yield return null;
        }
        Debug.Log("Preparation completed!");
    }
}
```
