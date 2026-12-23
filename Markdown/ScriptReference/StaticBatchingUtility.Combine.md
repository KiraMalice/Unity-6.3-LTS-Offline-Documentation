---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticBatchingUtility.Combine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticBatchingUtility.Combine.html"
source_sha256: 623e7a690cd52baac96b939283fe54b40d48b4c0a2d2841dd211951dfbf6ed64
---

# [StaticBatchingUtility](StaticBatchingUtility.md).Combine

## Declaration

```csharp
public static void Combine(GameObject staticBatchRoot);
```

### Parameters

| Parameter | Description |
| --- | --- |
| staticBatchRoot | The GameObject that should become the root of the combined batch. |

### Description

Combines all children GameObjects of the `staticBatchRoot` for static batching.

Static batching is a [draw call batching](../Manual/DrawCallBatching.md) method that combines meshes that don't move to reduce [draw calls](../Manual/optimizing-draw-calls.md). For more information about static batching, see [Static batching](../Manual/static-batching.md).  
  
This method copies the mesh data of the GameObjects into a single internal mesh. Each original GameObject is still present in the Scene which means Unity can still cull them individually.  
  
All child GameObjects under the `staticBatchRoot` must be eligible for static batching. For information on the eligibility requirements for static batching, see [Static batching at runtime](../Manual/static-batching#runtime.html).  
  
After you combine the GameObjects, you can't change the [Transform](Transform.md) properties of the children. However, you can change the Transform properties of the `staticBatchRoot`. Doing so transforms the entire combined batch.  
  
Note: You don't need to use this method with GameObjects you marked as Batching Static in the Editor. Unity prepares these GameObjects for static batching when it builds the Player.  
  
See also: [Mesh.CombineMeshes](Mesh.CombineMeshes.md), [Mesh.isReadable](Mesh-isReadable.md).

---

## Declaration

```csharp
public static void Combine(GameObject[] gos,
GameObject staticBatchRoot);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gos | The GameObjects to prepare for static batching. |
| staticBatchRoot | The GameObject that should become the root of the combined batch. |

### Description

Combines all GameObjects in `gos` for static batching and treats `staticBatchRoot` as the root.

Static batching is a [draw call batching](../Manual/DrawCallBatching.md) method that combines meshes that don't move to reduce [draw calls](../Manual/optimizing-draw-calls.md). For more information about static batching, see [Static batching](../Manual/static-batching.md).  
  
This method copies the mesh data of the GameObjects into a single internal mesh. Each original GameObject is still present in the Scene which means Unity can still cull them individually.  
  
All GameObjects in `gos` must be eligible for static batching. For information on what a GameObject needs to be eligible for static batching, see [Static batching at runtime](../Manual/static-batching#runtime.html).  
  
After you combine the GameObjects, you can't change the [Transform](Transform.md) properties of the children. However, you can change the Transform properties of the `staticBatchRoot`. Doing so transforms the entire combined batch.  
  
Note: You don't need to use this API on GameObjects you marked as Batching Static in the Editor. Unity prepares these GameObjects for static batching when it builds the Player.  
  
  
  
See also: [Mesh.CombineMeshes](Mesh.CombineMeshes.md), [Mesh.isReadable](Mesh-isReadable.md).
