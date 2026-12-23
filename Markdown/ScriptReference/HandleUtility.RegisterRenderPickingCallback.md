---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.RegisterRenderPickingCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.RegisterRenderPickingCallback.html"
source_sha256: f0ad7b24cec0fce1f36c0b6a0fe8c7a73f0973bdce02e6543eac9c2e31e5ab9c
---

# [HandleUtility](HandleUtility.md).RegisterRenderPickingCallback

## Declaration

```csharp
public static bool RegisterRenderPickingCallback(HandleUtility.RenderPickingCallback renderPickingCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPickingCallback | The delegate object to register to the callback. |

### Returns

**bool**
True if the registration succeeds. False if the callback is already registered.

### Description

Registers a callback to invoke when Unity renders for picking.

Use this callback to render custom geometries on top of the existing scene objects to the picking render texture, so that the GameObjects represented by custom geometries can be picked.  
  
Each rendering must write out a [Vector4](Vector4.md)-typed `selectionId` to the picking render texture. The `selectionId` is encoded from the [pickingIndex](RenderPickingArgs-pickingIndex.md) passed into the callback through the [RenderPickingArgs](RenderPickingArgs.md) struct using the function [HandleUtility.EncodeSelectionId](HandleUtility.EncodeSelectionId.md). You can render multiple SelectionIds in one callback if they are encoded sequentially from incrementing the `pickingIndex`, and you return the total number of rendered picking indices when returning from the callback.  
  
Most Unity shaders have a "ScenePickingPass" pass that can be used for the rendering. Use [Material.FindPass](Material.FindPass.md) with the pass name "ScenePickingPass" to find the index of the shader pass from a [Material](Material.md), and use this pass index when you call APIs such as [Material.SetPass](Material.SetPass.md). Note that you can only use render functions that are considered to take effect immediately, such as [Graphics.DrawMeshNow](Graphics.DrawMeshNow.md) and [Graphics.DrawProceduralNow](Graphics.DrawProceduralNow.md) (instead of their non-immediate counterparts [Graphics.DrawMesh](Graphics.DrawMesh.md) and [Graphics.DrawProcedural](Graphics.DrawProcedural.md)). The alternative is to record your rendering to a [CommandBuffer](Rendering.CommandBuffer.md) object, and call [Graphics.ExecuteCommandBuffer](Graphics.ExecuteCommandBuffer.md) after the recording.  
  
The picking render texture has already been bound as the active render texture when it entered the callback. You can change the active render texture during the callback, but you must restore the active render texture before exiting the callback.  
  
Your rendering must respect the ignore and filter GameObject sets passed to the callback through the [RenderPickingArgs](RenderPickingArgs.md) struct argument to determine under the current context what should be rendered. Refer to [RenderPickingArgs](RenderPickingArgs.md) for more information.  
  
After rendering, return a [RenderPickingResult](RenderPickingResult.md) struct with the number of picking indices you used, and another callback function to invoke to resolve the picking index to a GameObject reference to be selected once the user ends up clicking on the rendered pixel under the mouse. If nothing needs to render, you can return the struct with [renderedPickingIndexCount](RenderPickingResult-renderedPickingIndexCount.md) being 0, or simply [RenderPickingResult.NoOperation](RenderPickingResult.NoOperation.md). Refer to [RenderPickingResult](RenderPickingResult.md) for more information.  
  
The method throws `InvalidOperationException` if you try to call it inside render picking callbacks.  
  
Additional resources: [UnregisterRenderPickingCallback](HandleUtility.UnregisterRenderPickingCallback.md).
