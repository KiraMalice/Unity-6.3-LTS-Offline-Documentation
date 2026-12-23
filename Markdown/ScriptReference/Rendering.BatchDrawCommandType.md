---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandType.html"
source_sha256: ba68d67f3c83f9d20a8fe66e190ba2ab4ba12725a390aae6136652a8e1eb9c32
---

# BatchDrawCommandType

enumeration

## Declaration

```csharp

```

### Description

Enumerates the different draw command types a [BatchRendererGroup](Rendering.BatchRendererGroup.md) can draw.

This is used in [BatchDrawRange](Rendering.BatchDrawRange.md) to say from what draw command stream the batch will read the commands.

### Properties

| Property | Description |
| --- | --- |
| [Direct](Rendering.BatchDrawCommandType.Direct.md) | A direct draw command with a mesh and material. |
| [Indirect](Rendering.BatchDrawCommandType.Indirect.md) | An indirect draw command with a mesh and material. |
| [Procedural](Rendering.BatchDrawCommandType.Procedural.md) | A procedural draw command. Has a material but vertex data is procedurally fetched by the shader. |
| [ProceduralIndirect](Rendering.BatchDrawCommandType.ProceduralIndirect.md) | A procedural indirect draw command. Has a material but vertex data is procedurally fetched by the shader. |
