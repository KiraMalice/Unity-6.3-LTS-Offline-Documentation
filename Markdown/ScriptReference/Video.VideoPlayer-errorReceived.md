---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-errorReceived.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-errorReceived.html"
source_sha256: 8fa4c6b0016e86341b3295a45df11644d0fb84ff36e04e54b2ce5d6bde095334
---

# [VideoPlayer](Video.VideoPlayer.md).errorReceived

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The error message (string) the VideoPlayer reports. |

### Description

The VideoPlayer uses this callback to report various types of errors.

The types of errors the VideoPlayer reports include:

- HTTP connection problems.
- Issues finding the file.
- Unsupported file types.
- Permission issues.
- Runtime issues.

This is useful if you want to log errors and debug so that it’s easier to diagnose issues. You can also use it to implement fallback solutions, for example, you can display an error message or try to play an alternative video.  
  
Additional resources: [ErrorEventHandler](Video.VideoPlayer.ErrorEventHandler.md).

```csharp
using UnityEngine;
using UnityEngine.Video;

public class ErrorReceivedExample : MonoBehaviour
{
    public VideoPlayer videoPlayer;
    void Start()
    {
        videoPlayer = GetComponent<VideoPlayer>();
        if (videoPlayer != null)
        {
            // When the VideoPlayer detects an error, call this OnErrorReceived function. 
            videoPlayer.errorReceived += OnErrorReceived;
            videoPlayer.Play();
        }
    }

    void OnErrorReceived(VideoPlayer vp, string message)
    {
        Debug.LogError("Error received: " + message);
    }
}
```
