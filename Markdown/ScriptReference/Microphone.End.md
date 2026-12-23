---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Microphone.End.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Microphone.End.html"
source_sha256: ef785b25c95e0e7c21984ac54f4e0d885573aaa759609e611fa0928ef2e37f42
---

# [Microphone](Microphone.md).End

[Switch to Manual](../Manual/class-Microphone.md "Go to Microphone Component in the Manual")

## Declaration

```csharp
public static void End(string deviceName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deviceName | The name of the device. |

### Description

Stops recording.

If you pass a null or empty string for the device name then the default microphone will be used. You can get a list of available microphone devices from the [devices](Microphone-devices.md) property.
