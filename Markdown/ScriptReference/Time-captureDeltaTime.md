---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-captureDeltaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-captureDeltaTime.html"
source_sha256: 203073bb42205383e4cca76f1bd4acaa7f7dff32cbd633f68084be4719d98bde
---

# [Time](Time.md).captureDeltaTime

## Declaration

```csharp
public static float captureDeltaTime;
```

### Description

Slows your application’s playback time to allow Unity to save screenshots in between frames.

If this property has a non-zero value then [Time.time](Time-time.md) increases at an interval of captureDeltaTime (scaled by [Time.timeScale](Time-timeScale.md)) regardless of
real time and the duration of a frame. This is useful if you want to capture a movie where you need a constant frame rate and want to leave enough time between
frames to save screen images.  
  
 **Note:** captureDeltaTime does not have any affect on [Time.unscaledTime](Time-unscaledTime.md). Therefore, if parts of your application rely on it for animations or other effects, captureDeltaTime
might not be enough to capture a movie.

```csharp
using UnityEngine;
using System.Collections;

// Capture frames as a screenshot sequence. Images are
// stored as PNG files in a folder - these can be combined into
// a movie using image utility software (eg, QuickTime Pro).

public class ExampleClass : MonoBehaviour
{
    // The folder to contain our screenshots.
    // If the folder exists we will append numbers to create an empty folder.
    public string folder = "ScreenshotFolder";
    public int frameRate = 25;
    void Start()
    {
        // Set the playback framerate (real time will not relate to game time after this).
        Time.captureDeltaTime = 1.0f / frameRate;

        // Create the folder
        System.IO.Directory.CreateDirectory(folder);
    }

    void Update()
    {
        // Append filename to folder name (format is '0005 shot.png"')
        string name = string.Format("{0}/{1:D04} shot.png", folder, Time.frameCount);

        // Capture the screenshot to the specified file.
        ScreenCapture.CaptureScreenshot(name);
    }
}
```
