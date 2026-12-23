---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.Pipe.SendData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.Pipe.SendData.html"
source_sha256: bf724c31c948e5669595a29693c4fa9e967ba753952636126bf3ba747457dba5
---

**Removed**

# [ProcessorInstance.Pipe](Audio.ProcessorInstance.Pipe.md).SendData

## Declaration

```csharp
Obsolete 


public bool SendData(TAudioContext context,
ref T data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context key which targets the other logical thread receiver. |
| data | The data to be received in the other logical thread. |

### Returns

**bool**
True if this operation is currently possible. This can fail for instance when the [ProcessorInstance](Audio.ProcessorInstance.md)
is being in process of being disposed through ControlContext.DestroyProcessor,
so you must guard against this if you are transferring resources.

### Description

Send data from [IRealtime](Audio.ProcessorInstance.IRealtime.md) to IControl\_1 or vice versa.
