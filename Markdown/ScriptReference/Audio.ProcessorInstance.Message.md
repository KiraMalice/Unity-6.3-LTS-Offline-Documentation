---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.Message.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.Message.html"
source_sha256: b0fc01bccdaba6ef1b2f63449ee14346dc4c290252b79288a8da8d15b82bd933
---

**Removed**

# Message

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp
Obsolete
```

### Description

A by-reference wrapper around something sent from [ControlContext.SendMessage](Audio.ControlContext.SendMessage.md).

Since this has no defined type, you will need to test with Message.Is to discern between different
message types being delivered to you.
