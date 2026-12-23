---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.TransformAccessArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.TransformAccessArray.html"
source_sha256: eadf1a29fd51c4a87e588c1e06df0879f65988518bf5d4eaa084bde0e27ad73a
---

# TransformAccessArray

struct in
UnityEngine.Jobs

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

TransformAccessArray.

### Properties

| Property | Description |
| --- | --- |
| [capacity](Jobs.TransformAccessArray-capacity.md) | Returns array capacity. |
| [isCreated](Jobs.TransformAccessArray-isCreated.md) | isCreated. |
| [length](Jobs.TransformAccessArray-length.md) | Length. |
| [this[int]](Jobs.TransformAccessArray.Index_operator.md) | Array indexer. |

### Constructors

| Constructor | Description |
| --- | --- |
| [TransformAccessArray](Jobs.TransformAccessArray-ctor.md) | Construct a TransformAccessArray with enough memory allocated to hold the specified number of transforms, and with initial length of 0. |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](Jobs.TransformAccessArray.Add.md) | Add Transform to the end of the TransformAccessArray. |
| [Dispose](Jobs.TransformAccessArray.Dispose.md) | Dispose. |
| [GetTransformHandle](Jobs.TransformAccessArray.GetTransformHandle.md) | Get a TransformHandle for the transform at the specified index in the TransformAccessArray. |
| [RemoveAtSwapBack](Jobs.TransformAccessArray.RemoveAtSwapBack.md) | Removes an item at index. |
| [SetTransformHandle](Jobs.TransformAccessArray.SetTransformHandle.md) | Set transform at the specified index from the TransformHandle provided. |
| [SetTransformHandles](Jobs.TransformAccessArray.SetTransformHandles.md) | Replace entire contents of TransformAccessArray with provided transforms. |
| [SetTransforms](Jobs.TransformAccessArray.SetTransforms.md) | Replace entire contents of TransformAccessArray with provided transforms. |

### Static Methods

| Method | Description |
| --- | --- |
| [Allocate](Jobs.TransformAccessArray.Allocate.md) | Allocate. |
