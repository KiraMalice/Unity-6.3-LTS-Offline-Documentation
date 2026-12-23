---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Microphone.Start.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Microphone.Start.html"
source_sha256: 8c85b265b85fb629f61386f1a578fc639c277ed2aee11821260ee9d1f21db5fe
---

# [Microphone](Microphone.md).Start

[Switch to Manual](../Manual/class-Microphone.md "Go to Microphone Component in the Manual")

## Declaration

```csharp
public static AudioClip Start(string deviceName,
bool loop,
int lengthSec,
int frequency);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deviceName | The name of the device. |
| loop | Indicates whether the recording should continue recording if lengthSec is reached, and wrap around and record from the beginning of the AudioClip. |
| lengthSec | Is the length of the AudioClip produced by the recording. |
| frequency | The sample rate of the AudioClip produced by the recording. Use [AudioSettings.outputSampleRate](AudioSettings-outputSampleRate.md) so the recording matches the project's output sample rate. |

### Returns

**AudioClip**
The function returns null if the recording fails to start.

### Description

Start Recording with device.

If you pass a null or empty string for the device name then the default microphone is used. You can get a list of available microphone devices from the [devices](Microphone-devices.md) property and the range of sample rates supported by a microphone from the [GetDeviceCaps](Microphone.GetDeviceCaps.md) property.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Start recording with built-in Microphone and play the recorded audio right away
    void Start()
    {
        AudioSource audioSource = GetComponent<AudioSource>();
        audioSource.clip = Microphone.Start("Built-in Microphone", true, 10, AudioSettings.outputSampleRate);
        audioSource.Play();
    }
}
```
