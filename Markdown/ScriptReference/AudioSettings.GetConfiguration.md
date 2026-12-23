---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings.GetConfiguration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings.GetConfiguration.html"
source_sha256: d058e23c0ebb425595357d0e278ea4b710380780d8682ca6a46dc2a328e433f7
---

# [AudioSettings](AudioSettings.md).GetConfiguration

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp
public static AudioConfiguration GetConfiguration();
```

### Returns

**AudioConfiguration**
The new configuration to be applied.

### Description

Returns the current configuration of the audio device and system. The values in the struct may then be modified and reapplied via [AudioSettings.Reset](AudioSettings.Reset.md).

See [AudioSettings.Reset](AudioSettings.Reset.md) for an example.
