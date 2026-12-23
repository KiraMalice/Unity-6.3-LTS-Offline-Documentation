---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioConfiguration-numVirtualVoices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioConfiguration-numVirtualVoices.html"
source_sha256: 4e9a5359f555013a48f2f5db89e4ad701a330e0b14f801dbd06866022ba1d726
---

# [AudioConfiguration](AudioConfiguration.md).numVirtualVoices

## Declaration

```csharp
public int numVirtualVoices;
```

### Description

The maximum number of managed sounds in the game. Beyond this limit sounds will simply stop playing.

**WebGL:** This setting doesn't affect WebGL because there is no limit on the number of audio channels in the WebGL platform.
For an example of how to use this property, refer to [AudioSettings.Reset](AudioSettings.Reset.md).
