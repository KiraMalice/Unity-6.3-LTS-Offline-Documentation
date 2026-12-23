---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings.AudioConfigurationChangeHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings.AudioConfigurationChangeHandler.html"
source_sha256: ec257a8ddb7e1234dc470f696cb52e414fe6a3e9941c9b0304abe2b7eda092a4
---

# [AudioSettings](AudioSettings.md).AudioConfigurationChangeHandler

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp
public delegate void AudioConfigurationChangeHandler(bool deviceWasChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deviceWasChanged | True if the change was caused by an device change. |

### Description

A delegate called whenever the global audio settings are changed, either by [AudioSettings.Reset](AudioSettings.Reset.md) or by an external device change such as the OS control panel changing the sample rate or because the default output device was changed, for example when plugging in an HDMI monitor or a USB headset.

See [AudioSettings.Reset](AudioSettings.Reset.md) for an example.
