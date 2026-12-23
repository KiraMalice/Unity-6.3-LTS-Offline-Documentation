---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-isPlaying.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-isPlaying.html"
source_sha256: e6177df5d43eb85911523d8e4a3fd06a53e4e500aa777898cba6ba7fa4f525be
---

# [WebCamTexture](WebCamTexture.md).isPlaying

## Declaration

```csharp
public bool isPlaying;
```

### Description

Returns if the camera is currently playing.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Tries to start the camera and outputs to the console if is was sucessful or not.
    void Start()
    {
        WebCamTexture webcamTexture = new WebCamTexture();
        webcamTexture.Play();
        Debug.Log(webcamTexture.isPlaying);
    }
}
```
