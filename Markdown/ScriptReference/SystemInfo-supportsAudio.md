---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsAudio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsAudio.html"
source_sha256: 801b5c3b4922e9170a8ceb30e0ee45ba93c7d19c83da3ee3b88eda95305bcf4e
---

# [SystemInfo](SystemInfo.md).supportsAudio

## Declaration

```csharp
public static bool supportsAudio;
```

### Description

Is there an Audio device available for playback? (Read Only)

If Unity Audio is disabled, this function will return `false`.  
  
**WebGL**: This function is not supported and will always return `true`.
