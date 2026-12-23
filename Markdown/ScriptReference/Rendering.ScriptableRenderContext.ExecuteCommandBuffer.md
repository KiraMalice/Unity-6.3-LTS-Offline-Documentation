---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.ExecuteCommandBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.ExecuteCommandBuffer.html"
source_sha256: 8efd392960286eddd2bdc543f7dd11f07f4afdf7f54992cdfa7ebee1266c086a
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).ExecuteCommandBuffer

## Declaration

```csharp
public void ExecuteCommandBuffer(Rendering.CommandBuffer commandBuffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commandBuffer | Specifies the Command Buffer to execute. |

### Description

Schedules the execution of a custom graphics Command Buffer.

During the call to [ScriptableRenderContext.ExecuteCommandBuffer](Rendering.ScriptableRenderContext.ExecuteCommandBuffer.md), [ScriptableRenderContext](Rendering.ScriptableRenderContext.md) registers the commandBuffer parameter into its own internal list of commands to execute.
The actual execution of these commands (including the commands stored in the custom commandBuffer) happens during [ScriptableRenderContext.Submit](Rendering.ScriptableRenderContext.Submit.md).  
  
Make sure that you call ExecuteCommandBuffer before other ScriptableRenderContext methods (such as DrawRenderers, DrawShadows) if your draw calls depend on a state of the pipeline that you specify in a CommandBuffer.
The code sample below illustrates a case when commands are submitted in an incorrect order ; followed by a case that behaves as expected:

```csharp
using UnityEngine;
using UnityEngine.Rendering;

internal class ExecuteCommandBufferExample
{
    // TODO: replace with actual settings
    ScriptableRenderContext scriptableRenderContext;
    DrawingSettings drawingSettings;
    CullingResults cullingResults = new CullingResults();
    FilteringSettings filteringSettings = new FilteringSettings();

    Matrix4x4 myViewMatrix = Matrix4x4.Scale(new Vector3(2f, 2f, 2f));

    public void DrawRenderersExampleIncorrect()
    {
        CommandBuffer myCommandBuffer = new CommandBuffer();

        myCommandBuffer.SetViewMatrix(myViewMatrix);

        scriptableRenderContext.DrawRenderers(cullingResults, ref drawingSettings, ref filteringSettings);
        // NO! When scriptableRenderContext submits the DrawRenderers command, it will not know about myViewMatrix :(

        scriptableRenderContext.ExecuteCommandBuffer(myCommandBuffer);
        myCommandBuffer.Clear();
    }

    public void DrawRenderersExampleBetter()
    {
        CommandBuffer myCommandBuffer = new CommandBuffer();

        myCommandBuffer.SetViewMatrix(myViewMatrix);

        scriptableRenderContext.ExecuteCommandBuffer(myCommandBuffer);
        myCommandBuffer.Clear();

        scriptableRenderContext.DrawRenderers(cullingResults, ref drawingSettings, ref filteringSettings);
        // OK! During next scriptableRenderContext.Submit() call, scriptableRenderContext will set myViewMatrix *before* drawing the renderers.
    }
}
```

Additional resources: [CommandBuffer](Rendering.CommandBuffer.md).
