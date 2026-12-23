---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Microphone.GetDeviceCaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Microphone.GetDeviceCaps.html"
source_sha256: f13fe99ec9f18ea710f8ba7fa01d2292d2a989e52d3523fda8aa895a307345f5
---

# [Microphone](Microphone.md).GetDeviceCaps

[Switch to Manual](../Manual/class-Microphone.md "Go to Microphone Component in the Manual")

## Declaration

```csharp
public static void GetDeviceCaps(string deviceName,
out int minFreq,
out int maxFreq);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deviceName | The name of the device. |
| minFreq | Returns the minimum sampling frequency of the device. |
| maxFreq | Returns the maximum sampling frequency of the device. |

### Description

Get the frequency capabilities of a device.

Passing null or an empty string for the device name will select the default device. You can use the [devices](Microphone-devices.md) property to get a list of all available microphones.  
  
When both `minFreq` and `maxFreq` parameters return `0`, the device supports any frequency.  
  
**Note:** On Android and iOS, the returned values might not reflect the device's actual capabilities. The minimum and maximum frequencies are often reported as `16000` or `0` even when recording at other sample rates works. Use the returned values as a hint rather than a strict constraint on these platforms.
