---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScreenCapture.CaptureScreenshotAsTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScreenCapture.CaptureScreenshotAsTexture.html"
source_sha256: 40aa726965a5c086c4df76c38ebb7e9749f973d830a52c675c837888b14dd915
---

# [ScreenCapture](ScreenCapture.md).CaptureScreenshotAsTexture

## Declaration

```csharp
public static Texture2D CaptureScreenshotAsTexture(int superSize);
```

## Declaration

```csharp
public static Texture2D CaptureScreenshotAsTexture(ScreenCapture.StereoScreenCaptureMode stereoCaptureMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| superSize | Factor by which to increase resolution. |
| stereoCaptureMode | Specifies the eye texture to capture when stereo rendering is enabled. |

### Description

Captures a screenshot of the game view into a Texture2D object.

When `superSize` parameter is larger than 1, a larger resolution screenshot will be
produced. For example, passing 4 will make the screenshot be 4x4 larger than it normally
would. This is useful to produce screenshots for printing.  
  
**Important**: To ensure reliable results, always wait until the frame rendering process is complete before calling this method. To guarantee this, you can call it from a coroutine that yields on [WaitForEndOfFrame](WaitForEndOfFrame.md).

```csharp
using UnityEngine;
using System.Collections;

public class ScreenShotter : MonoBehaviour
{
    IEnumerator RecordFrame()
    {
        yield return new WaitForEndOfFrame();
        var texture = ScreenCapture.CaptureScreenshotAsTexture();
        // do something with texture

        // cleanup
        Object.Destroy(texture);
    }

    public void LateUpdate()
    {
        StartCoroutine(RecordFrame());
    }
}
```
