---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Microphone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Microphone.html"
source_sha256: 5cf62f4105f8232b38372cc3f0be2fe6b1cea4844a76413187401dd1dee7bf74
---

# Microphone

class in
UnityEngine

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

[Switch to Manual](../Manual/class-Microphone.md "Go to Microphone Component in the Manual")

## Declaration

```csharp

```

### Description

Use this class to record to an [AudioClip](AudioClip.md) using a connected microphone.

You can get a list of connected microphones from the [devices](Microphone-devices.md) property and then use the [Start](Microphone.Start.md) and [End](Microphone.End.md) functions to start or end a recording session using one of the available devices.  
  
**Note:** Microphone is not supported in the Unity Web player.

### Static Properties

| Property | Description |
| --- | --- |
| [devices](Microphone-devices.md) | A list of available microphone devices, identified by name. |

### Static Methods

| Method | Description |
| --- | --- |
| [End](Microphone.End.md) | Stops recording. |
| [GetDeviceCaps](Microphone.GetDeviceCaps.md) | Get the frequency capabilities of a device. |
| [GetPosition](Microphone.GetPosition.md) | Get the current recording position in samples. |
| [IsRecording](Microphone.IsRecording.md) | Query if a device is currently recording. |
| [Start](Microphone.Start.md) | Start Recording with device. |
