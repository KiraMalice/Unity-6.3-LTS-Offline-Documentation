---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoClip-sRGB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoClip-sRGB.html"
source_sha256: 4046ac90bcca10dfb70c929303935cccd10bcfe084d50fdf36e868fc70248964
---

# [VideoClip](Video.VideoClip.md).sRGB

## Declaration

```csharp
public bool sRGB;
```

### Description

Whether the imported clip contains sRGB color data (Read Only).

This setting controls whether sRGB->Linear color space conversion is done when the [VideoPlayer](Video.VideoPlayer.md) is loading the video data into textures. This setting is only relevant when [Linear color space](../Manual/LinearLighting.md) is used.  
  
Most movies store color data in sRGB color space. Set [VideoClipImporter.sRGBClip](VideoClipImporter-sRGBClip.md) to true in most cases.  
  
Non-color movies are commonly stored as linear values, and the GPU should not perform color space conversions. Set to false in the [VideoClipImporter](VideoClipImporter.md) for non-color movies.  
  
This setting corresponds to [VideoClipImporter.sRGBClip](VideoClipImporter-sRGBClip.md) in the video clip importer.  
  
Additional resources: [PlayerSettings.colorSpace](PlayerSettings-colorSpace.md).

```csharp
using UnityEngine;
using UnityEngine.Video;

public class SRGBExample : MonoBehaviour
{
    VideoPlayer videoPlayer;

    void Start()
    {
        videoPlayer = GetComponent<VideoPlayer>();
        // Get the VideoClip from the VideoPlayer
        VideoClip clip = videoPlayer.clip;

        if (clip != null)
        {
            // Output if the clip contains sRGB color data.  
            Debug.Log("Does this clip use sRGB color data? : " + clip.sRGB);
        }
        else
        {
            Debug.LogError("No VideoClip assigned to the VideoPlayer.");
        }
    }
}
```
