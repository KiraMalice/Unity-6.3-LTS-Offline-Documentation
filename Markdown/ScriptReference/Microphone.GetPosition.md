---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Microphone.GetPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Microphone.GetPosition.html"
source_sha256: 4b6a0da18947bbd46d1b2b96a3256cf990097ac7b85cbed9bb626dd4d9b73f1b
---

# [Microphone](Microphone.md).GetPosition

[Switch to Manual](../Manual/class-Microphone.md "Go to Microphone Component in the Manual")

## Declaration

```csharp
public static int GetPosition(string deviceName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deviceName | The name of the device. |

### Returns

**int**
The current position in the recording buffer, in samples. To convert to seconds, divide by the clip's sample rate (frequency).

### Description

Get the current recording position in samples.

If you pass a null or empty string for the device name then the default microphone will be used. You can get a list of available microphone devices from the [devices](Microphone-devices.md) property.  
  
You can use this to control latency. For example, to achieve roughly `30 ms` latency, poll `GetPosition` until the returned value advances by the number of samples that equal `30 ms` at the clip's sample rate. Then start playing the audio.
