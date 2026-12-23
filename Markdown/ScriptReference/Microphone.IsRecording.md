---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Microphone.IsRecording.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Microphone.IsRecording.html"
source_sha256: 07c5dde6afbb574092a79cb000bc93045f29ddc4faab4a1fd428c302e75ee135
---

# [Microphone](Microphone.md).IsRecording

[Switch to Manual](../Manual/class-Microphone.md "Go to Microphone Component in the Manual")

## Declaration

```csharp
public static bool IsRecording(string deviceName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deviceName | The name of the device. |

### Description

Query if a device is currently recording.

If you pass a null or empty string for the device name then the default microphone will be used. You can get a list of available microphone devices from the [devices](Microphone-devices.md) property.
