---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.ICapabilities-isRealtime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.ICapabilities-isRealtime.html"
source_sha256: a01570af7376ceebc2fc6cd54e839b3feff9d38c7b90fa870696240c475aab10
---

# [GeneratorInstance.ICapabilities](Audio.GeneratorInstance.ICapabilities.md).isRealtime

## Declaration

```csharp
public bool isRealtime;
```

### Description

Declare whether this [GeneratorInstance](Audio.GeneratorInstance.md) must be treated as a source rendering in real time.
Realtime generators must be processed at the same sampling rate and buffer size as the system they run in.

Realtime [GeneratorInstance](Audio.GeneratorInstance.md)s shall return the same output every time they are processed.
Additionally, the system enforces the buffer size of the passed-in ChannelBuffer equals the length of the
AudioFormat.bufferSize that the [ControlContext](Audio.ControlContext.md) runs in.  
  
 Use cases include hardware devices that cannot be rendered at arbitrary rate, or systematic graphs that render ahead of time.
If you are not sure whether your [GeneratorInstance](Audio.GeneratorInstance.md) is realtime or not, you should set this to false.
  
  
Additional resources: GeneratorInstance.IControl\_1.Configure
