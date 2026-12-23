---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-generatorInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-generatorInstance.html"
source_sha256: 482abce3a56ed03ea3c5b65a61ade8539f8ec1ec8a95241f2e742f8b24112230
---

# [AudioSource](AudioSource.md).generatorInstance

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public Audio.ProcessorInstance generatorInstance;
```

### Description

A handle to the currently playing Generator, if it can be controlled by scripting.

You can use [ControlContext.builtIn](Audio.ControlContext-builtIn.md) to script and issue commands to the Generator. Since the [AudioSource](AudioSource.md) owns the Generator, you can check for the existence using [ControlContext.Exists](Audio.ControlContext.Exists.md).
