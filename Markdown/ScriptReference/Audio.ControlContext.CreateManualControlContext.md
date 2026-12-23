---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.CreateManualControlContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.CreateManualControlContext.html"
source_sha256: 3119063a85457ad0fb615ee6270ff9fe8d93e21f0881dac95a3e2990422972b4
---

# [ControlContext](Audio.ControlContext.md).CreateManualControlContext

## Declaration

```csharp
public static Audio.ControlContext.Manual CreateManualControlContext(ref Audio.AudioFormat format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | The initial [AudioFormat](Audio.AudioFormat.md) the returned ControlContext.Manual will run in. |

### Returns

**Manual**
A ControlContext.Manual you own and control, that must later be disposed.

### Description

Create a new [ControlContext](Audio.ControlContext.md) with additional functionality you can drive manually.

This context is completely separate from builtIn and shares no data, lifetime or callbacks.
It's an error to mix and match [ProcessorInstance](Audio.ProcessorInstance.md)s from different [ControlContext](Audio.ControlContext.md)s.
You must manually destroy this instance.
