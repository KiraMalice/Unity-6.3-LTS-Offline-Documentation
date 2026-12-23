---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.html"
source_sha256: 0e0521344ef62011f132592fc0c9122af02ea260f219a145c2aafc7af0630610
---

# VideoPlayer

class in
UnityEngine.Video

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.VideoModule](UnityEngine.VideoModule.md)

## Declaration

```csharp

```

### Description

Plays video content onto a target.

Content can be either a [VideoClip](Video.VideoClip.md) imported asset or a URL such as `file://` or `http://`. Video content will be projected onto one of the supported targets, such as camera background or [RenderTexture](RenderTexture.md).
If the video content includes transparency, this transparency will be present in the target, allowing objects behind the video target to be visible. When the data [VideoPlayer.source](Video.VideoPlayer-source.md) is set to URL, the audio and video description of what is being played will only be initialized once the [VideoPlayer](Video.VideoPlayer.md) preparation is completed. You can test this with [VideoPlayer.isPrepared](Video.VideoPlayer-isPrepared.md).  
  
Refer to [Video file compatibility](../Manual/VideoSources-FileCompatibility.md) for more information on supported video file formats.  
  
**The following demonstrates a few features of the VideoPlayer:**

```csharp
// Examples of VideoPlayer function

using UnityEngine;
using UnityEngine.Video;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Will attach a VideoPlayer to the main camera.
        GameObject camera = GameObject.Find("Main Camera");

        // VideoPlayer automatically targets the camera backplane when it is added
        // to a camera object, no need to change videoPlayer.targetCamera.
        var videoPlayer = camera.AddComponent<UnityEngine.Video.VideoPlayer>();

        // Play on awake defaults to true. Set it to false to avoid the url set
        // below to auto-start playback since we're in Start().
        videoPlayer.playOnAwake = false;

        // By default, VideoPlayers added to a camera will use the far plane.
        // Let's target the near plane instead.
        videoPlayer.renderMode = UnityEngine.Video.VideoRenderMode.CameraNearPlane;

        // This will cause our Scene to be visible through the video being played.
        videoPlayer.targetCameraAlpha = 0.5F;

        // Set the video to play. URL supports local absolute or relative paths.
        // Here, using absolute.
        videoPlayer.url = "/Users/graham/movie.mov";

        // Skip the first 100 frames.
        videoPlayer.frame = 100;

        // Restart from beginning when done.
        videoPlayer.isLooping = true;

        // Each time we reach the end, we slow down the playback by a factor of 10.
        videoPlayer.loopPointReached += EndReached;

        // Start playback. This means the VideoPlayer may have to prepare (reserve
        // resources, pre-load a few frames, etc.). To better control the delays
        // associated with this preparation one can use videoPlayer.Prepare() along with
        // its prepareCompleted event.
        videoPlayer.Play();
    }

    void EndReached(UnityEngine.Video.VideoPlayer vp)
    {
        vp.playbackSpeed = vp.playbackSpeed / 10.0F;
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [controlledAudioTrackMaxCount](Video.VideoPlayer-controlledAudioTrackMaxCount.md) | Maximum number of audio tracks that can be controlled. (Read Only) |

### Properties

| Property | Description |
| --- | --- |
| [aspectRatio](Video.VideoPlayer-aspectRatio.md) | Defines how the video content will be stretched to fill the target area. |
| [audioOutputMode](Video.VideoPlayer-audioOutputMode.md) | Destination for the audio embedded in the video. |
| [audioTrackCount](Video.VideoPlayer-audioTrackCount.md) | Number of audio tracks found in the data source currently configured. (Read Only) |
| [canSetDirectAudioVolume](Video.VideoPlayer-canSetDirectAudioVolume.md) | Whether direct-output volume controls are supported for the current platform and video format. (Read Only) |
| [canSetPlaybackSpeed](Video.VideoPlayer-canSetPlaybackSpeed.md) | Whether you can change the playback speed. (Read Only) |
| [canSetSkipOnDrop](Video.VideoPlayer-canSetSkipOnDrop.md) | Whether frame-skipping to maintain synchronization can be controlled. (Read Only) |
| [canSetTime](Video.VideoPlayer-canSetTime.md) | Whether you can change the current time using the VideoPlayer.time or VideoPlayer.frame properties. (Read Only) |
| [canSetTimeUpdateMode](Video.VideoPlayer-canSetTimeUpdateMode.md) | Whether you can change the time source followed by the VideoPlayer. (Read Only) |
| [canStep](Video.VideoPlayer-canStep.md) | Returns true if the VideoPlayer can step forward through the video content. (Read Only) |
| [clip](Video.VideoPlayer-clip.md) | The clip being played by the VideoPlayer. |
| [clockTime](Video.VideoPlayer-clockTime.md) | The clock time that the VideoPlayer follows to schedule its samples. The clock time is expressed in seconds. (Read Only) |
| [controlledAudioTrackCount](Video.VideoPlayer-controlledAudioTrackCount.md) | Number of audio tracks that this VideoPlayer will take control of. |
| [externalReferenceTime](Video.VideoPlayer-externalReferenceTime.md) | Reference time of the external clock the VideoPlayer uses to correct its drift. |
| [frame](Video.VideoPlayer-frame.md) | The frame index of the currently available frame in VideoPlayer.texture. |
| [frameCount](Video.VideoPlayer-frameCount.md) | Number of frames in the current video content. (Read Only) |
| [frameRate](Video.VideoPlayer-frameRate.md) | The frame rate of the clip or URL in frames/second. (Read Only) |
| [height](Video.VideoPlayer-height.md) | The height of the images in the VideoClip, or URL, in pixels. (Read Only) |
| [isLooping](Video.VideoPlayer-isLooping.md) | Determines whether the VideoPlayer restarts from the beginning when it reaches the end of the clip. |
| [isPaused](Video.VideoPlayer-isPaused.md) | Whether playback is paused. (Read Only) |
| [isPlaying](Video.VideoPlayer-isPlaying.md) | Returns whether the VideoPlayer is currently playing the content. |
| [isPrepared](Video.VideoPlayer-isPrepared.md) | Returns whether the VideoPlayer has successfully prepared the content to be played. |
| [length](Video.VideoPlayer-length.md) | The length of the VideoClip, or the URL, in seconds. (Read Only) |
| [pixelAspectRatioDenominator](Video.VideoPlayer-pixelAspectRatioDenominator.md) | Denominator of the pixel aspect ratio (num:den) for the VideoClip or the URL. (Read Only) |
| [pixelAspectRatioNumerator](Video.VideoPlayer-pixelAspectRatioNumerator.md) | Numerator of the pixel aspect ratio (num:den) for the VideoClip or the URL. (Read Only) |
| [playbackSpeed](Video.VideoPlayer-playbackSpeed.md) | Factor by which the basic playback rate will be multiplied. |
| [playOnAwake](Video.VideoPlayer-playOnAwake.md) | Whether the content will start playing back as soon as the component awakes. |
| [renderMode](Video.VideoPlayer-renderMode.md) | Where the video content will be drawn. |
| [sendFrameReadyEvents](Video.VideoPlayer-sendFrameReadyEvents.md) | Enables the frameReady events. |
| [skipOnDrop](Video.VideoPlayer-skipOnDrop.md) | Whether the VideoPlayer is allowed to skip frames to catch up with current time. |
| [source](Video.VideoPlayer-source.md) | The source that the VideoPlayer uses for playback. |
| [targetCamera](Video.VideoPlayer-targetCamera.md) | Camera component to draw to when VideoPlayer.renderMode is set to either VideoRenderMode.CameraFarPlane or VideoRenderMode.CameraNearPlane. |
| [targetCamera3DLayout](Video.VideoPlayer-targetCamera3DLayout.md) | Type of 3D content contained in the source video media. |
| [targetCameraAlpha](Video.VideoPlayer-targetCameraAlpha.md) | Overall transparency level of the target camera plane video. |
| [targetMaterialProperty](Video.VideoPlayer-targetMaterialProperty.md) | Material texture property which is targeted when VideoPlayer.renderMode is set to Video.VideoTarget.MaterialOverride. |
| [targetMaterialRenderer](Video.VideoPlayer-targetMaterialRenderer.md) | Renderer which is targeted when VideoPlayer.renderMode is set to Video.VideoTarget.MaterialOverride |
| [targetTexture](Video.VideoPlayer-targetTexture.md) | RenderTexture to draw to when VideoPlayer.renderMode is set to VideoRenderMode.RenderTexture. |
| [texture](Video.VideoPlayer-texture.md) | Internal texture in which video content is placed. (Read Only) |
| [time](Video.VideoPlayer-time.md) | The presentation time of the currently available frame in VideoPlayer.texture in seconds. |
| [timeReference](Video.VideoPlayer-timeReference.md) | The clock that the VideoPlayer observes to detect and correct drift. |
| [timeUpdateMode](Video.VideoPlayer-timeUpdateMode.md) | The clock source used by the VideoPlayer to derive its current time. |
| [url](Video.VideoPlayer-url.md) | The file URL or web URL that the VideoPlayer reads content from. |
| [waitForFirstFrame](Video.VideoPlayer-waitForFirstFrame.md) | Determines whether the VideoPlayer will wait for the first frame to be loaded into the texture before starting playback when VideoPlayer.playOnAwake is on. |
| [width](Video.VideoPlayer-width.md) | The width of the images in the VideoClip, or URL, in pixels. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [EnableAudioTrack](Video.VideoPlayer.EnableAudioTrack.md) | Enable/disable audio track decoding. Only effective when the VideoPlayer is not currently playing. |
| [GetAudioChannelCount](Video.VideoPlayer.GetAudioChannelCount.md) | The number of audio channels in the specified audio track. |
| [GetAudioLanguageCode](Video.VideoPlayer.GetAudioLanguageCode.md) | Returns the language code, if any, for the specified track. |
| [GetAudioSampleRate](Video.VideoPlayer.GetAudioSampleRate.md) | Gets the audio track sampling rate in Hertz. |
| [GetDirectAudioMute](Video.VideoPlayer.GetDirectAudioMute.md) | Gets the direct-output audio mute status for the specified track. |
| [GetDirectAudioVolume](Video.VideoPlayer.GetDirectAudioVolume.md) | Return the direct-output volume for specified track. |
| [GetTargetAudioSource](Video.VideoPlayer.GetTargetAudioSource.md) | Gets the AudioSource that will receive audio samples for the specified track if VideoPlayer.audioOutputMode is set to VideoAudioOutputMode.AudioSource. |
| [IsAudioTrackEnabled](Video.VideoPlayer.IsAudioTrackEnabled.md) | Whether decoding for the specified audio track is enabled. See VideoPlayer.EnableAudioTrack for distinction with mute. |
| [Pause](Video.VideoPlayer.Pause.md) | Pauses the playback and leaves the current time intact. |
| [Play](Video.VideoPlayer.Play.md) | Starts or resumes the playback of a video. |
| [Prepare](Video.VideoPlayer.Prepare.md) | Prepares the playback engine so that it's ready for playback. |
| [SetDirectAudioMute](Video.VideoPlayer.SetDirectAudioMute.md) | Set the direct-output audio mute status for the specified track. |
| [SetDirectAudioVolume](Video.VideoPlayer.SetDirectAudioVolume.md) | Set the direct-output audio volume for the specified track. |
| [SetTargetAudioSource](Video.VideoPlayer.SetTargetAudioSource.md) | Sets the AudioSource that will receive audio samples for the specified track if this audio target is selected with VideoPlayer.audioOutputMode. |
| [StepForward](Video.VideoPlayer.StepForward.md) | Immediately advance the current time by one frame. |
| [Stop](Video.VideoPlayer.Stop.md) | Stops the playback and sets the current time to 0. |

### Events

| Event | Description |
| --- | --- |
| [clockResyncOccurred](Video.VideoPlayer-clockResyncOccurred.md) | Invoked when the VideoPlayer clock is synced back to its VideoTimeReference. |
| [errorReceived](Video.VideoPlayer-errorReceived.md) | The VideoPlayer uses this callback to report various types of errors. |
| [frameDropped](Video.VideoPlayer-frameDropped.md) | Invoked when the video decoder does not produce a frame as per the time source during playback. |
| [frameReady](Video.VideoPlayer-frameReady.md) | The VideoPlayer invokes this event when a new frame is ready to be displayed. |
| [loopPointReached](Video.VideoPlayer-loopPointReached.md) | The VideoPlayer emits this event when the video reaches the end of its playback. |
| [prepareCompleted](Video.VideoPlayer-prepareCompleted.md) | The VideoPlayer invokes this event when the video is ready for playback. |
| [seekCompleted](Video.VideoPlayer-seekCompleted.md) | Invoke after a seek operation completes. |
| [started](Video.VideoPlayer-started.md) | The VideoPlayer emits this event when the video starts to play. |

### Delegates

| Delegate | Description |
| --- | --- |
| [ErrorEventHandler](Video.VideoPlayer.ErrorEventHandler.md) | Delegate type for VideoPlayer events that contain an error message. |
| [EventHandler](Video.VideoPlayer.EventHandler.md) | Delegate type for all events without parameters emitted by VideoPlayers. |
| [FrameReadyEventHandler](Video.VideoPlayer.FrameReadyEventHandler.md) | Delegate type for VideoPlayer events that carry a frame number. |
| [TimeEventHandler](Video.VideoPlayer.TimeEventHandler.md) | Delegate type for VideoPlayer events that carry a time position. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [enabled](Behaviour-enabled.md) | True if this Behaviour is enabled, otherwise false. |
| [isActiveAndEnabled](Behaviour-isActiveAndEnabled.md) | Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called. |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BroadcastMessage](Component.BroadcastMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object or any of its children. |
| [CompareTag](Component.CompareTag.md) | Checks the GameObject's tag against the defined tag. |
| [GetComponent](Component.GetComponent.md) | Gets a reference to a component of type T on the same GameObject as the component specified. |
| [GetComponentInChildren](Component.GetComponentInChildren.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any child of the GameObject. |
| [GetComponentIndex](Component.GetComponentIndex.md) | Gets the index of the component on its parent GameObject. |
| [GetComponentInParent](Component.GetComponentInParent.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any parent of the GameObject. |
| [GetComponents](Component.GetComponents.md) | Gets references to all components of type T on the same GameObject as the component specified. |
| [GetComponentsInChildren](Component.GetComponentsInChildren.md) | Gets references to all components of type T on the same GameObject as the component specified, and any child of the GameObject. |
| [GetComponentsInParent](Component.GetComponentsInParent.md) | Gets references to all components of type T on the same GameObject as the component specified, and any parent of the GameObject. |
| [SendMessage](Component.SendMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object. |
| [SendMessageUpwards](Component.SendMessageUpwards.md) | Calls the method named methodName on every MonoBehaviour in this game object and on every ancestor of the behaviour. |
| [TryGetComponent](Component.TryGetComponent.md) | Gets the component of the specified type, if it exists. |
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
