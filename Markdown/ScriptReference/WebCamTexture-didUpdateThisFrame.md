---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-didUpdateThisFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-didUpdateThisFrame.html"
source_sha256: ab11814e03b63d2f436318ebd145c4d160948c0de3a27800ac28df4163a24508
---

# [WebCamTexture](WebCamTexture.md).didUpdateThisFrame

## Declaration

```csharp
public bool didUpdateThisFrame;
```

### Description

Did the video buffer update this frame?

Use this to check if the video buffer has changed since the last frame. When setting a low frame rate,
it is likely that the video will update slower than the game. Since it would not make sense to do expensive video
processing in each Update call, check this value before doing any processing.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    WebCamTexture webcamTexture;
    Color32[] data;

    void Start()
    {
        // Start web cam feed
        webcamTexture =  new WebCamTexture();
        webcamTexture.Play();
        data = new Color32[webcamTexture.width * webcamTexture.height];
    }

    void Update()
    {
        if (webcamTexture.didUpdateThisFrame)
        {
            webcamTexture.GetPixels32(data);
            // Do processing of data here.
        }
    }
}
```
