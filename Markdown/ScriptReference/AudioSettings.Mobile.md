---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings.Mobile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings.Mobile.html"
source_sha256: ae512b3f668b67545a35b41e7133622512b8063f5d778debfbdbb559f9d30260
---

# Mobile

class in
UnityEngine

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp

```

### Description

This class encapsulates properties and methods to handle audio output thread on iOS/Android.

You may be able to reduce the power consumption of your app or game by using this class. In general, for apps with simple
looped music and short sound effects, you should set [AudioSettings.Mobile.stopAudioOutputOnMute](AudioSettings.Mobile-stopAudioOutputOnMute.md) to true, and also call
[AudioSettings.Mobile.StopAudioOutput](AudioSettings.Mobile.StopAudioOutput.md) if the user of your app sets music/sound volume to 0 in game settings. This helps to reduce
power consumption on most mobile devices. Also you can check [AudioSettings.Mobile.muteState](AudioSettings.Mobile-muteState.md) property and listen to
[AudioSettings.Mobile.OnMuteStateChanged](AudioSettings.Mobile.OnMuteStateChanged.md) event to stop/start audio output thread when required.  
  
However, if your game or app has more complex sound or music logic, doing this could cause synchronization issues. In particular, any sounds playing
when output is stopped are resumed from the same position when output is restarted, and so may be out of sync with any gameplay code that continued
to run during that time. Therefore this setting may not be suitable if you are relying on gameplay elements that should be synchronized with parts of
audio that may be continuing to play during output being switched off or on.

### Static Properties

| Property | Description |
| --- | --- |
| [audioOutputStarted](AudioSettings.Mobile-audioOutputStarted.md) | Returns true if audio output thread is working. |
| [muteState](AudioSettings.Mobile-muteState.md) | Returns true if current device media volume is 0. |
| [stopAudioOutputOnMute](AudioSettings.Mobile-stopAudioOutputOnMute.md) | Set this property to true to make audio output thread automatically stop when device media volume is set to 0 and to start it again when volume is not 0. |

### Static Methods

| Method | Description |
| --- | --- |
| [StartAudioOutput](AudioSettings.Mobile.StartAudioOutput.md) | Starts audio output thread on Android/iOS. |
| [StopAudioOutput](AudioSettings.Mobile.StopAudioOutput.md) | Stops audio thread on Android/iOS. |

### Events

| Event | Description |
| --- | --- |
| [OnMuteStateChanged](AudioSettings.Mobile.OnMuteStateChanged.md) | A delegate called whenever the device mute state is changed. |
