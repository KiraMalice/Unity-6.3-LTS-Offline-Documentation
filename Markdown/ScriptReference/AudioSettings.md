---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings.html"
source_sha256: 2f499a679ef60013fec5d199744ac84e22a9b4da951a7a5a611a4ffceddd22d8
---

# AudioSettings

class in
UnityEngine

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Controls the global audio settings from script.

Setup speaker output and format.

### Static Properties

| Property | Description |
| --- | --- |
| [audioSpatialExperience](AudioSettings-audioSpatialExperience.md) | Determines if the Unity app's final mixed audio stream is spatialized. |
| [driverCapabilities](AudioSettings-driverCapabilities.md) | Returns the speaker mode capability of the current audio driver. (Read Only) |
| [dspTime](AudioSettings-dspTime.md) | Returns the current time of the audio system. |
| [outputSampleRate](AudioSettings-outputSampleRate.md) | Get the mixer's current output rate. |
| [speakerMode](AudioSettings-speakerMode.md) | AudioSettings.speakerMode is deprecated. Use AudioSettings.GetConfiguration and AudioSettings.Reset to adjust audio settings instead. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetConfiguration](AudioSettings.GetConfiguration.md) | Returns the current configuration of the audio device and system. The values in the struct may then be modified and reapplied via AudioSettings.Reset. |
| [GetDSPBufferSize](AudioSettings.GetDSPBufferSize.md) | Get the mixer's buffer size in samples. |
| [GetSpatializerPluginName](AudioSettings.GetSpatializerPluginName.md) | Returns the name of the spatializer selected on the currently-running platform. |
| [GetSpatializerPluginNames](AudioSettings.GetSpatializerPluginNames.md) | Returns an array with the names of all the available spatializer plugins. |
| [Reset](AudioSettings.Reset.md) | Changes the device configuration and invokes the AudioSettings.OnAudioConfigurationChanged delegate with the argument deviceWasChanged=false. There's no guarantee that the exact settings specified are used, but Unity automatically uses the closest match that it supports. Note: This can cause main thread stalls if AudioSettings.Reset is called when objects are loading asynchronously. |
| [SetSpatializerPluginName](AudioSettings.SetSpatializerPluginName.md) | Sets the spatializer plugin for all platform groups. If a null or empty string is passed in, the existing spatializer plugin will be cleared. |

### Events

| Event | Description |
| --- | --- |
| [OnAudioConfigurationChanged](AudioSettings.OnAudioConfigurationChanged.md) | Unity calls this event whenever the global audio settings change. |

### Delegates

| Delegate | Description |
| --- | --- |
| [AudioConfigurationChangeHandler](AudioSettings.AudioConfigurationChangeHandler.md) | A delegate called whenever the global audio settings are changed, either by AudioSettings.Reset or by an external device change such as the OS control panel changing the sample rate or because the default output device was changed, for example when plugging in an HDMI monitor or a USB headset. |
