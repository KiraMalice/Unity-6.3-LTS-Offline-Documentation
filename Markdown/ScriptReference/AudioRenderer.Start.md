---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioRenderer.Start.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioRenderer.Start.html"
source_sha256: 653556ef3de12d62828ab96ae287d2d0e0e4b5d49a5c2845f84917eb9d267d84
---

# [AudioRenderer](AudioRenderer.md).Start

## Declaration

```csharp
public static bool Start();
```

### Returns

**bool**
Returns `true` if the engine was switched into output recording mode. It returns `false` if the engine is already recording, or if the platform doesn't support this API.

### Description

Enters audio recording mode. After this Unity will output silence until [AudioRenderer.Stop](AudioRenderer.Stop.md) is called.

While recording, Unity performs audio rendering on the main thread instead of the audio thread, which can increase frame times.
