---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawRange-drawCommandsType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawRange-drawCommandsType.html"
source_sha256: 12d0dd955c70fed08b48d9befc30f75c589447eddbb06fb0937b96e686d2c43f
---

# [BatchDrawRange](Rendering.BatchDrawRange.md).drawCommandsType

## Declaration

```csharp
public Rendering.BatchDrawCommandType drawCommandsType;
```

### Description

The [BatchDrawCommandType](Rendering.BatchDrawCommandType.md) that apply to draw commands in this draw range.

The value set here controls from which command array in [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md) the range will read commands from.  
  
 A value of [BatchDrawCommandType.Direct](Rendering.BatchDrawCommandType.Direct.md) will read from [BatchCullingOutputDrawCommands.drawCommands](Rendering.BatchCullingOutputDrawCommands-drawCommands.md),
a value of [BatchDrawCommandType.Indirect](Rendering.BatchDrawCommandType.Indirect.md) will read from [BatchCullingOutputDrawCommands.indirectDrawCommands](Rendering.BatchCullingOutputDrawCommands-indirectDrawCommands.md)
and so on.
