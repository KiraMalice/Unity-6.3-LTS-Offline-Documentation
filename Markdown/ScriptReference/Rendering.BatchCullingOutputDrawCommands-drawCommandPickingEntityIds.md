---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutputDrawCommands-drawCommandPickingEntityIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutputDrawCommands-drawCommandPickingEntityIds.html"
source_sha256: ffb6c3ec77fdd0853246a96e033555486cd198d8b113492794e58bb66f296078
---

# [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md).drawCommandPickingEntityIds

## Declaration

```csharp
public EntityId* drawCommandPickingEntityIds;
```

### Description

The entityIDs that are associated with the draw commands.

Unity only uses this command when it renders object-picking or selection data in the Editor, which is when [BatchCullingContext.viewType](Rendering.BatchCullingContext-viewType.md) is equal to [BatchCullingViewType.Picking](Rendering.BatchCullingViewType.Picking.md) or [BatchCullingViewType.SelectionOutline](Rendering.BatchCullingViewType.SelectionOutline.md). Otherwise, Unity ignores this value and you can leave it set to `null`.  
  
Each element in this array corresponds to a draw command in one of the various draw command arrays. The arrays are considered in the following order, which is the same order as they are defined in the struct:

1. The first [BatchCullingOutputDrawCommands.drawCommandCount](Rendering.BatchCullingOutputDrawCommands-drawCommandCount.md) elements correspond to the draw commands in [BatchCullingOutputDrawCommands.drawCommands](Rendering.BatchCullingOutputDrawCommands-drawCommands.md).
2. The next [BatchCullingOutputDrawCommands.indirectDrawCommandCount](Rendering.BatchCullingOutputDrawCommands-indirectDrawCommandCount.md) elements correspond to the draw commands in [BatchCullingOutputDrawCommands.indirectDrawCommands](Rendering.BatchCullingOutputDrawCommands-indirectDrawCommands.md).
3. The next [BatchCullingOutputDrawCommands.proceduralDrawCommandCount](Rendering.BatchCullingOutputDrawCommands-proceduralDrawCommandCount.md) elements correspond to the draw commands in [BatchCullingOutputDrawCommands.proceduralDrawCommands](Rendering.BatchCullingOutputDrawCommands-proceduralDrawCommands.md).
4. The last [BatchCullingOutputDrawCommands.proceduralIndirectDrawCommandCount](Rendering.BatchCullingOutputDrawCommands-proceduralIndirectDrawCommandCount.md) elements correspond to the draw commands in [BatchCullingOutputDrawCommands.proceduralIndirectDrawCommands](Rendering.BatchCullingOutputDrawCommands-proceduralIndirectDrawCommands.md).

The size of this array should be equal to the sum of [BatchCullingOutputDrawCommands.drawCommandCount](Rendering.BatchCullingOutputDrawCommands-drawCommandCount.md), [BatchCullingOutputDrawCommands.indirectDrawCommandCount](Rendering.BatchCullingOutputDrawCommands-indirectDrawCommandCount.md), [BatchCullingOutputDrawCommands.proceduralDrawCommandCount](Rendering.BatchCullingOutputDrawCommands-proceduralDrawCommandCount.md), and [BatchCullingOutputDrawCommands.proceduralIndirectDrawCommandCount](Rendering.BatchCullingOutputDrawCommands-proceduralIndirectDrawCommandCount.md).  
  
See Also: [BatchRendererGroup.SetPickingMaterial](Rendering.BatchRendererGroup.SetPickingMaterial.md).
