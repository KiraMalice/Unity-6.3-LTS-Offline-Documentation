---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingResult.html"
source_sha256: 3321fdeccf6e87b7bbb1c0284eb5cd4a134db11b41f147f3bd2a4dbd712836e1
---

# RenderPickingResult

struct in
UnityEditor

## Declaration

```csharp

```

### Description

This struct contains information to notify Unity the outcome of this render picking callback.

This struct type has to be returned from the [RenderPickingCallback](HandleUtility.RenderPickingCallback.md) to notify Unity of:

- The number of consecutive picking indices used during the callback
- The [ResolvePickingCallback](HandleUtility.ResolvePickingCallback.md) delegate to invoke when the user clicks on a pixel, whose value is the `selectionId` encoded from the picking index used during the callback. Refer to [resolver](RenderPickingResult-resolver.md) for more information.
- Alternatively, you can use a [ResolvePickingWithWorldPositionCallback](HandleUtility.ResolvePickingWithWorldPositionCallback.md) delegate if you need the world space position or the depth value for the resolve callback to work. Refer to [resolverWithWorldPos](RenderPickingResult-resolverWithWorldPos.md).

If nothing has been rendered, return [RenderPickingResult.NoOperation](RenderPickingResult.NoOperation.md).

### Static Properties

| Property | Description |
| --- | --- |
| [NoOperation](RenderPickingResult.NoOperation.md) | The constant value to be returned from RenderPickingCallback delegates signifying that nothing has been rendered. |

### Properties

| Property | Description |
| --- | --- |
| [renderedPickingIndexCount](RenderPickingResult-renderedPickingIndexCount.md) | The number of consecutive picking indices used during the current RenderPickingCallback. |
| [resolver](RenderPickingResult-resolver.md) | The callback to invoke to resolve a picking index into a GameObject reference. |
| [resolverWithWorldPos](RenderPickingResult-resolverWithWorldPos.md) | The callback to invoke to resolve a picking index into a GameObject reference. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RenderPickingResult](RenderPickingResult-ctor.md) | Constructs a RenderPickingResult value. |
