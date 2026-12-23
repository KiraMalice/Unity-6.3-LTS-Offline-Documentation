---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBufferExecutionFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBufferExecutionFlags.html"
source_sha256: a1fbef78d66fbef665a6466bb892f33760415f2969f8c51942599e4203ede1a3
---

# CommandBufferExecutionFlags

enumeration

## Declaration

```csharp

```

### Description

Flags describing the intention for how the command buffer will be executed. Set these via [CommandBuffer.SetExecutionFlags](Rendering.CommandBuffer.SetExecutionFlags.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.CommandBufferExecutionFlags.None.md) | When no flags are specified, the command buffer is considered valid for all means of execution. This is the default for new command buffers. |
| [AsyncCompute](Rendering.CommandBufferExecutionFlags.AsyncCompute.md) | Command buffers flagged for async compute execution will throw exceptions if non-compatible commands are added to them. See ScriptableRenderContext.ExecuteCommandBufferAsync and Graphics.ExecuteCommandBufferAsync. |
