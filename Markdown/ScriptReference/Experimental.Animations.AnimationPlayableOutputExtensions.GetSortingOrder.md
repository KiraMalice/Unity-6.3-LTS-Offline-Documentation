---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Animations.AnimationPlayableOutputExtensions.GetSortingOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Animations.AnimationPlayableOutputExtensions.GetSortingOrder.html"
source_sha256: f57b9626820582c8fa3d883d41f2a2ccb762bb8508af04b839c7ab496ad772be
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AnimationPlayableOutputExtensions](Experimental.Animations.AnimationPlayableOutputExtensions.md).GetSortingOrder

## Declaration

```csharp
public static ushort GetSortingOrder(Animations.AnimationPlayableOutput output);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) instance that calls this method. |

### Returns

**ushort**
Returns the sorting order of the output.

### Description

Gets the priority index of the specified [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md).

Default sorting order is set to 100.
