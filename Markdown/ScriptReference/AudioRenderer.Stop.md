---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioRenderer.Stop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioRenderer.Stop.html"
source_sha256: f7dc363e73395ff8c1e7c345fab18045d2c275244ce85851ab294739aef3179f
---

# [AudioRenderer](AudioRenderer.md).Stop

## Declaration

```csharp
public static bool Stop();
```

### Returns

**bool**
Returns `true` if the engine was recording when this method is called. Returns `false` if the engine wasn't recording, in which case Unity logs an error.

### Description

Exits audio recording mode. After this audio output will be audible again.

This returns audio rendering to the audio thread, which [AudioRenderer.Start](AudioRenderer.Start.md) moves onto the main thread.
