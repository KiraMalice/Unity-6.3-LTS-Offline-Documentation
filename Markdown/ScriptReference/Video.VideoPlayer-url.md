---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-url.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-url.html"
source_sha256: aac480c08baacff45c1025a08c66231bf35ba19581b3e4dc0d07eb26dbe278cb
---

# [VideoPlayer](Video.VideoPlayer.md).url

## Declaration

```csharp
public string url;
```

### Description

The file URL or web URL that the [VideoPlayer](Video.VideoPlayer.md) reads content from.

In addition to URLs, this property also accepts raw paths to local files. The raw paths can either be absolute on the platform or relative to the Player root.  
  
If the user sets both a [VideoPlayer.clip](Video.VideoPlayer-clip.md) and a [VideoPlayer.url](Video.VideoPlayer-url.md), the one that was set last takes precedence.  
  
**Examples**:

```csharp
using UnityEngine; 
using UnityEngine.Video; 

public class UrlExample : MonoBehaviour
{
    VideoPlayer videoPlayer;

    private void Start()
    {
        // Get the VideoPlayer component from the GameObject that contains this script.  
        videoPlayer = GetComponent<VideoPlayer>();

        // Using an absolute raw path to a local file.
        videoPlayer.url = "/Users/graham/movie.mov";

        // Using a relative raw path to a local file.
        videoPlayer.url = "subdirectory/videofiles/movie.mov";

        // Using a web URL.
        videoPlayer.url = "https://ia904602.us.archive.org/25/items/big-buck-bunny_202112/Big%20Buck%20Bunny.mp4";

        // Using a file URL.
        videoPlayer.url = "file:///Users/graham/movie.mov";
    }
}
```
