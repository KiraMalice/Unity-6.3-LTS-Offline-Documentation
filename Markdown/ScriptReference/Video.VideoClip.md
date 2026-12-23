---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoClip.html"
source_sha256: 2eecf487b9347c1cb6d170cae7dedf3f8de016a7328786d6442ebe4b9d00f784
---

# VideoClip

class in
UnityEngine.Video

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.VideoModule](UnityEngine.VideoModule.md)

## Declaration

```csharp

```

### Description

A container for video assets that can be used in the Vide.VideoPlayer component.

A VideoClip stores the video portion of a movie file using a codec that is appropriate for the target platform. The [VideoPlayer](Video.VideoPlayer.md) class references VideoClips.  
  
The following example shows how to assign a video clip to a video player and play it.  
  
Additional resources: [VideoPlayer](Video.VideoPlayer.md), [class-VideoClip](../Manual/class-VideoClip.md).

```csharp
using UnityEngine;
using UnityEngine.Video;

public class PlayClip : MonoBehaviour
{
    public VideoClip myVideoClip;
    public VideoPlayer videoPlayer;

    void Start()
    {
        // Assign the clip to the player
        videoPlayer.clip = myVideoClip;

        // Optionally configure video player settings

        videoPlayer.Play();
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [audioTrackCount](Video.VideoClip-audioTrackCount.md) | Gets the number of audio tracks that are embedded in the video clip. (Read Only). |
| [frameCount](Video.VideoClip-frameCount.md) | The length of the video clip in frames. (Read Only). |
| [frameRate](Video.VideoClip-frameRate.md) | The frame rate of the clip in frames per second. (Read Only). |
| [height](Video.VideoClip-height.md) | The height of the images in the video clip in pixels. (Read Only). |
| [length](Video.VideoClip-length.md) | The length of the video clip in seconds. (Read Only). |
| [originalPath](Video.VideoClip-originalPath.md) | Gets the original video clip file path as it was imported into Unity. (Read Only). |
| [pixelAspectRatioDenominator](Video.VideoClip-pixelAspectRatioDenominator.md) | Returns the denominator of the pixel aspect ratio (numerator:denominator). (Read Only). |
| [pixelAspectRatioNumerator](Video.VideoClip-pixelAspectRatioNumerator.md) | Returns the numerator of the pixel aspect ratio (numerator:denominator). (Read Only). |
| [sRGB](Video.VideoClip-sRGB.md) | Whether the imported clip contains sRGB color data (Read Only). |
| [width](Video.VideoClip-width.md) | The width of the images in the video clip in pixels. (Read Only). |

### Public Methods

| Method | Description |
| --- | --- |
| [GetAudioChannelCount](Video.VideoClip.GetAudioChannelCount.md) | Returns the number of channels in the audio track. For example, if the audio track is a stereo track, this function returns 2. |
| [GetAudioLanguage](Video.VideoClip.GetAudioLanguage.md) | Gets the language of the video clip’s audio tracks, if the audio tracks have an assigned language. |
| [GetAudioSampleRate](Video.VideoClip.GetAudioSampleRate.md) | Get the audio track sampling rate in hertz (Hz). |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
