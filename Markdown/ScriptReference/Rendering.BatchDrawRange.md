---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawRange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawRange.html"
source_sha256: c96eed7005a7b2195d90e8759a24e286e24fb19c796d0f2dfe79633ce6b4ab38
---

# BatchDrawRange

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Specifies a draw range of [draw commands](Rendering.BatchFilterSettings.md).

For more information, see [BatchRendererGroup](../Manual/batch-renderer-group.md).

### Properties

| Property | Description |
| --- | --- |
| [drawCommandsBegin](Rendering.BatchDrawRange-drawCommandsBegin.md) | The index of the first draw command inside the BatchCullingOutput.drawCommands array that this draw range applies to. |
| [drawCommandsCount](Rendering.BatchDrawRange-drawCommandsCount.md) | The number of draw commands, starting from BatchDrawRange.drawCommandsBegin, this draw range applies to. |
| [drawCommandsType](Rendering.BatchDrawRange-drawCommandsType.md) | The BatchDrawCommandType that apply to draw commands in this draw range. |
| [filterSettings](Rendering.BatchDrawRange-filterSettings.md) | The BatchFilterSettings that apply to draw commands in this draw range. |
