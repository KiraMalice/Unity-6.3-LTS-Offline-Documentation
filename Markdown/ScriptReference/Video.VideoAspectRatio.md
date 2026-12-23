---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoAspectRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoAspectRatio.html"
source_sha256: 290bb46d7ba71c18ff9e0e23205527a01eb4bf5768a9d60f1b42502ec1d991a9
---

# VideoAspectRatio

enumeration

## Declaration

```csharp

```

### Description

Use these methods to fit a video into your target area.

This enum gives you several options to manage how the VideoPlayer renders the video to a target area. To do this, the VideoPlayer adjusts or maintains the video's original aspect ratio.
If you render a video into a [RenderTexture](RenderTexture.md), and the aspect ratio of the [RenderTexture](RenderTexture.md) doesn't match that of the video being rendered, the [VideoPlayer](Video.VideoPlayer.md) automatically adds black bars around the video. If you render a video into a [Camera](Camera.md), any area around the video remains transparent.

```csharp
// This script switches between the aspect ratios when you press the Spacebar. 
// To set up your project for this script: 
// 1. Attach this script to a GameObject in your Scene. 
// 2. Add a VideoPlayer component to your GameObject.
// 3. Assign a VideoClip to your VideoPlayer. 

using UnityEngine;
using UnityEngine.Video;

public class VideoRenderModeExample : MonoBehaviour
{
    VideoPlayer videoPlayer;
    
    void Start()
    {
        videoPlayer = GetComponent<VideoPlayer>();

        // Make video play over the Scene. 
        videoPlayer.renderMode = VideoRenderMode.CameraNearPlane;
        Camera mainCamera = Camera.main; 
        videoPlayer.targetCamera = mainCamera;

        // Loop the video.
        videoPlayer.isLooping = true;

        // Set the default aspect ratio.
        videoPlayer.aspectRatio = VideoAspectRatio.Stretch;

        // Play the video.
        videoPlayer.Play();
    }

    private void Update()
    {
        // If you press the Spacebar, cycle through the aspect ratios.
        if (Input.GetKeyDown(KeyCode.Space))
        {
            VideoAspectRatio currentAspectRatio = videoPlayer.aspectRatio;

            // Cycle through the enum values and loop back around. 
            int nextAspectRatio = ((int)currentAspectRatio + 1) % System.Enum.GetValues(typeof(VideoAspectRatio)).Length;

            // Apply the new aspect ratio.
            videoPlayer.aspectRatio = (VideoAspectRatio)nextAspectRatio;

            Debug.Log($"Switched aspect ratio to: {videoPlayer.aspectRatio}");
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [NoScaling](Video.VideoAspectRatio.NoScaling.md) | Preserve the pixel size without adjusting for target area. |
| [FitVertically](Video.VideoAspectRatio.FitVertically.md) | Resize the image proportionally so that the height fits the target area. |
| [FitHorizontally](Video.VideoAspectRatio.FitHorizontally.md) | Resize the image proportionally so that the width fits the target area. |
| [FitInside](Video.VideoAspectRatio.FitInside.md) | Resize the image proportionally so that the content fits the target area. |
| [FitOutside](Video.VideoAspectRatio.FitOutside.md) | Resize the image proportionally so that the content fits the target area. The VideoPlayer automatically crops the image if needed. |
| [Stretch](Video.VideoAspectRatio.Stretch.md) | Resize the image non-proportionally to fit the target area. |
